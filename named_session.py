# Copyright (c) 2026 Rootiest
# SPDX-License-Identifier: AGPL-3.0-or-later

# Named kitty sessions: save the current layout under a name and restore it
# later, with the same rules as the automatic logout snapshot kept by
# session-autosave.py (shell cwds, auto-resumed and paused commands, tmux tabs
# reattached, scrollback).
#
# Runs inside kitty, driven by named-session.sh (the fzf picker):
#
#   kitten @ action kitten named_session.py save NAME [EXCLUDE_WINDOW_ID]
#   kitten @ action kitten named_session.py restore NAME here|window [ORIGIN_WINDOW_ID]
#
# Sessions live in $XDG_DATA_HOME/kitty/named-sessions/NAME/:
#   session.kitty-session   the rewritten session file (a normal kitty session)
#   scrollback/<id>         scrollback of each saved window
#   meta.json               summary shown by the picker

import importlib.util
import json
import os
import shlex
import shutil
import tempfile
import time
from typing import Any

from kittens.tui.handler import result_handler

KITTY_DIR = os.path.join(os.environ.get('XDG_CONFIG_HOME') or os.path.expanduser('~/.config'), 'kitty')
AUTOSAVE_SCRIPT = os.path.join(KITTY_DIR, 'session-autosave.py')
SESSIONS_DIR = os.path.join(os.environ.get('XDG_DATA_HOME') or os.path.expanduser('~/.local/share'), 'kitty', 'named-sessions')
SESSION_FILE = 'session.kitty-session'
SCROLLBACK_DIR = 'scrollback'
META_FILE = 'meta.json'


def main(args: list[str]) -> None:
    pass


def _autosave() -> Any:
    # session-autosave.py is a watcher, not an importable module (its name has
    # a dash), so load it by path to share its session rewriting rules.
    spec = importlib.util.spec_from_file_location('kitty_session_autosave', AUTOSAVE_SCRIPT)
    assert spec is not None and spec.loader is not None
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


def clean_name(name: str) -> str:
    name = name.strip().replace('/', '_')
    return '' if name in ('', '.', '..') else name


def _display_cmd(args: list[str], autosave: Any) -> str:
    if not args:
        return ''
    base = os.path.basename(args[0]).lstrip('-')
    if base == 'fish' and len(args) == 3 and args[1] in ('-C', '--init-command'):
        if autosave.RESTORE_PAUSED_SCRIPT in args[2]:
            try:
                return '⏸ ' + shlex.split(args[2])[-1]
            except ValueError:
                return '⏸ ' + args[2]
        return args[2]
    if base == 'tmux-tab.sh' and len(args) >= 3:
        return f'tmux: {args[2]}'
    return ' '.join(args)


def _summary(session_text: str, autosave: Any) -> list[dict[str, Any]]:
    from kitty.fast_data_types import get_options
    from kitty.session import parse_session

    home = os.path.expanduser('~')
    tabs = []
    for s in parse_session(session_text, get_options()):
        for t in s.tabs:
            windows = []
            for w in t.windows:
                ls = w.launch_spec
                opts = getattr(ls, 'opts', None)
                cwd = (getattr(opts, 'cwd', '') or t.cwd or '') if opts is not None else (t.cwd or '')
                if cwd == home or cwd.startswith(home + '/'):
                    cwd = '~' + cwd[len(home) :]
                windows.append({'cwd': cwd, 'cmd': _display_cmd(list(getattr(ls, 'args', []) or []), autosave)})
            tabs.append({'title': t.name, 'layout': t.layout, 'windows': windows})
    return tabs


def save(boss: Any, name: str, exclude_window_id: str = '') -> None:
    from kitty import logout_session as snap
    from kitty.session import default_save_as_session_opts

    autosave = _autosave()
    ser_opts = default_save_as_session_opts()
    ser_opts.os_window_geometry = True
    if exclude_window_id:
        ser_opts.match = f'not id:{exclude_window_id}'
    raw_lines = list(boss.serialize_state_as_session('', ser_opts))
    if not raw_lines:
        boss.show_error('Named session', 'Nothing to save.')
        return
    session = autosave._enhance_session(raw_lines, boss)
    from kitty.fast_data_types import get_options
    from kitty.session import parse_session

    ids = {w.serialized_id for s in parse_session(session, get_options()) for t in s.tabs for w in t.windows}

    os.makedirs(SESSIONS_DIR, mode=0o700, exist_ok=True)
    tdir = tempfile.mkdtemp(dir=SESSIONS_DIR, prefix='.saving-')
    try:
        os.mkdir(os.path.join(tdir, SCROLLBACK_DIR), 0o700)
        for window in boss.all_windows:
            if window.id in ids and (data := snap.scrollback_for_restore(window.screen)):
                snap.write_private_file(os.path.join(tdir, SCROLLBACK_DIR, str(window.id)), data)
        active = boss.active_window
        if active is not None and active.id not in ids and (tab := active.tabref()) is not None:
            active = tab.overlay_parent(active)  # the picker overlay is not saved
        tabs = _summary(session, autosave)
        meta = {
            'name': name,
            'saved_at': time.time(),
            'tabs': tabs,
            'num_tabs': len(tabs),
            'num_windows': sum(len(t['windows']) for t in tabs),
            'active_window_id': active.id if active is not None and active.id in ids else 0,
        }
        snap.write_private_file(os.path.join(tdir, META_FILE), json.dumps(meta, indent=2).encode())
        snap.write_private_file(os.path.join(tdir, SESSION_FILE), session.encode())
        dest = os.path.join(SESSIONS_DIR, name)
        old = ''
        if os.path.exists(dest):
            old = tempfile.mkdtemp(dir=SESSIONS_DIR, prefix='.old-')
            os.rmdir(old)
            os.rename(dest, old)
        os.rename(tdir, dest)
        if old:
            shutil.rmtree(old, ignore_errors=True)
    except BaseException:
        shutil.rmtree(tdir, ignore_errors=True)
        raise


def _is_fresh_tab(tab: Any, origin_window_id: int) -> bool:
    # A tab holding only an untouched shell (plus overlays like the picker)
    windows = [w for w in tab if tab.overlay_parent(w) is None]
    if len(windows) != 1:
        return False
    w = windows[0]
    return w.id == origin_window_id and w.at_prompt and not w.last_cmd_cmdline


def restore(boss: Any, name: str, where: str = 'here', origin_window_id: int = 0) -> None:
    from kitty import logout_session as snap
    from kitty.fast_data_types import get_options
    from kitty.session import parse_session

    path = os.path.join(SESSIONS_DIR, name)
    try:
        with open(os.path.join(path, SESSION_FILE)) as f:
            raw = f.read()
    except OSError as e:
        boss.show_error('Named session', f'Cannot read session {name!r}: {e}')
        return
    try:
        with open(os.path.join(path, META_FILE)) as f:
            saved_at = float(json.load(f).get('saved_at', 0))
    except (OSError, ValueError):
        saved_at = os.path.getmtime(os.path.join(path, SESSION_FILE))

    sessions = list(parse_session(raw, get_options()))
    stamp = time.strftime('%c', time.localtime(saved_at))
    marker = f'\r\n\x1b[m\x1b[7m Restored session {name!r} saved {stamp} \x1b[m\r\n'
    for s in sessions:
        for t in s.tabs:
            for w in t.windows:
                try:
                    with open(os.path.join(path, SCROLLBACK_DIR, str(w.serialized_id)), 'rb') as f:
                        data = f.read()
                except OSError:
                    continue
                w.restored_scrollback = (snap.sanitize_restored_output(data.decode('utf-8', 'replace')) + marker).encode()

    origin = boss.window_id_map.get(origin_window_id) if origin_window_id else None
    origin_tab = origin.tabref() if origin is not None else None
    tm = boss.active_tab_manager
    for i, s in enumerate(sessions):
        if not s.tabs:
            continue
        if i == 0 and where == 'here' and tm is not None:
            tm.add_tabs_from_session(s)
        else:
            boss.add_os_window(s)

    if where == 'here' and origin_tab is not None and _is_fresh_tab(origin_tab, origin_window_id):
        boss.close_tab_no_confirm(origin_tab)


@result_handler(no_ui=True)
def handle_result(args: list[str], answer: str, target_window_id: int, boss: Any) -> None:
    usage = 'usage: named_session.py save NAME [EXCLUDE_ID] | restore NAME here|window [ORIGIN_ID]'
    if len(args) < 3:
        boss.show_error('Named session', usage)
        return
    cmd, name, rest = args[1], clean_name(args[2]), args[3:]
    if not name:
        boss.show_error('Named session', f'Invalid session name: {args[2]!r}')
        return
    if cmd == 'save':
        save(boss, name, rest[0] if rest else '')
    elif cmd == 'restore':
        where = rest[0] if rest else 'here'
        origin = int(rest[1]) if len(rest) > 1 and rest[1].isdigit() else 0
        restore(boss, name, where, origin)
    else:
        boss.show_error('Named session', usage)
