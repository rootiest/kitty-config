# Rootiest Kitty Configuration

```none
 ██▀███   ▒█████   ▒█████  ▄▄▄█████▓ ██▓▓█████   ██████ ▄▄▄█████▓
▓██ ▒ ██▒▒██▒  ██▒▒██▒  ██▒▓  ██▒ ▓▒▓██▒▓█   ▀ ▒██    ▒ ▓  ██▒ ▓▒
▓██ ░▄█ ▒▒██░  ██▒▒██░  ██▒▒ ▓██░ ▒░▒██▒▒███   ░ ▓██▄   ▒ ▓██░ ▒░
▒██▀▀█▄  ▒██   ██░▒██   ██░░ ▓██▓ ░ ░██░▒▓█  ▄   ▒   ██▒░ ▓██▓ ░
░██▓ ▒██▒░ ████▓▒░░ ████▓▒░  ▒██▒ ░ ░██░░▒████▒▒██████▒▒  ▒██▒ ░
░ ▒▓ ░▒▓░░ ▒░▒░▒░ ░ ▒░▒░▒░   ▒ ░░   ░▓  ░░ ▒░ ░▒ ▒▓▒ ▒ ░  ▒ ░░
  ░▒ ░ ▒░  ░ ▒ ▒░   ░ ▒ ▒░     ░     ▒ ░ ░ ░  ░░ ░▒  ░ ░    ░
  ░░   ░ ░ ░ ░ ▒  ░ ░ ░ ▒    ░       ▒ ░   ░   ░  ░  ░    ░
   ░         ░ ░      ░ ░            ░     ░  ░      ░
░▒▓█▓▒░░▒▓█▓▒░▒▓█▓▒░▒▓████████▓▒░▒▓████████▓▒░▒▓█▓▒░░▒▓█▓▒░
░▒▓█▓▒░░▒▓█▓▒░▒▓█▓▒░  ░▒▓█▓▒░      ░▒▓█▓▒░   ░▒▓█▓▒░░▒▓█▓▒░
░▒▓█▓▒░░▒▓█▓▒░▒▓█▓▒░  ░▒▓█▓▒░      ░▒▓█▓▒░   ░▒▓█▓▒░░▒▓█▓▒░
░▒▓███████▓▒░░▒▓█▓▒░  ░▒▓█▓▒░      ░▒▓█▓▒░    ░▒▓██████▓▒░
░▒▓█▓▒░░▒▓█▓▒░▒▓█▓▒░  ░▒▓█▓▒░      ░▒▓█▓▒░      ░▒▓█▓▒░
░▒▓█▓▒░░▒▓█▓▒░▒▓█▓▒░  ░▒▓█▓▒░      ░▒▓█▓▒░      ░▒▓█▓▒░
░▒▓█▓▒░░▒▓█▓▒░▒▓█▓▒░  ░▒▓█▓▒░      ░▒▓█▓▒░      ░▒▓█▓▒░

        ▄████▄   ▒█████   ███▄    █   █████▒
        ▒██▀ ▀█  ▒██▒  ██▒ ██ ▀█   █ ▓██   ▒
        ▒▓█    ▄ ▒██░  ██▒▓██  ▀█ ██▒▒████ ░
        ▒▓▓▄ ▄██▒▒██   ██░▓██▒  ▐▌██▒░▓█▒  ░
        ▒ ▓███▀ ░░ ████▓▒░▒██░   ▓██░░▒█░
        ░ ░▒ ▒  ░░ ▒░▒░▒░ ░ ▒░   ▒ ▒  ▒ ░
        ░  ▒     ░ ▒ ▒░ ░ ░░   ░ ▒░ ░
        ░        ░ ░ ░ ▒     ░   ░ ░  ░ ░
        ░ ░          ░ ░           ░
        ░

            _..---...,""-._     ,/}/)
         .''        ,      ``..'(/-<
        /   _      {      )         \
       ;   _ `.     `.   <         a(
     ,'   ( \  )      `.  \ __.._ .: y
    (  <\_-) )'-.____...\  `._   //-'
     `. `-' /-._)))      `-._)))
       `...'
```

The rootiest kitty configuration you will ever see!

## Installation

1. Install [kitty](https://sw.kovidgoyal.net/kitty/)

2. Install pre-requisites

   - Required
     - [Nerd Fonts](https://github.com/ryanoasis/nerd-fonts/) -
       Nerd Fonts glyphs are required.
     - [Rootiest Iosevka](https://git.rootiest.dev/rootiest/rootiest-iosevka) -
       the terminal font.
   - Optional
     - [fish](https://fishshell.com/)
     - [neovim](https://neovim.io/)
     - [tmux](https://github.com/tmux/tmux) and [fzf](https://github.com/junegunn/fzf) (for restorable tmux tabs)
     - [fzf](https://github.com/junegunn/fzf) and [jq](https://jqlang.org/) (for the named session picker)

3. Backup your current kitty configuration (if you have one)

   ```bash
   mv ~/.config/kitty ~/.config/kitty.bak
   ```

4. Clone the repository

   ```bash
   git clone --recurse-submodules https://git.rootiest.dev/rootiest/kitty-config.git ~/.config/kitty
   ```

5. **Enjoy!** 🎉

## Features

- Smart key bindings with NeoVim-aware passthrough
- Integration with NeoVim (kitty-scrollback.nvim for in-editor scrollback)
- Integration with fish shell
- Optional scrollback history logging when windows and panes close, through [Rootiest Fish](https://git.rootiest.dev/rootiest/fish-config)
- Automatic session autosave and restore across reboots and closing the last kitty window (`session-autosave.py`)
- Restorable tmux tabs with fzf session picker (`tmux-tab.sh`)
- Named session layouts saved and restored on demand (`named-session.sh`, `named_session.py`)
- MRU tab switcher overlay with live tab previews on `ctrl+tab` / `ctrl+shift+tab` ([kitty-tab-switcher](https://git.rootiest.dev/rootiest/kitty-tab-switcher), a git submodule)
- Catppuccin Mocha theme with a green accent (`themes/catppuccin-mocha.conf`), 75% background opacity and blur
- Tab bar fallback for other themes, with no Nerd Font needed for its symbols (`themes/tab-bar-fallback.conf`)
- Cursor trail effect for enhanced visibility
- Highly-tuned Iosevka Rootiest v2 font with custom OpenType features
- Wayland-native display
- Single clean session with splits layout
- Keys for side-by-side (`ctrl+shift+|`) and stacked (`ctrl+shift+_`) splits, and for moving a pane into the last used tab (`ctrl+F4`) or a chosen one (`ctrl+shift+F4`). KDE uses `ctrl+F4` to switch desktops by default, so unbind it there first
- Named sessions with an fzf picker (F11, quick save on Shift+F11) and config reload (F12)
- Integrates cleanly with other Rootiest projects

## Configuration

### Theme

The Theme section of `kitty.conf` loads two files from `themes/`:

- **`tab-bar-fallback.conf`** sets the tab bar symbols and title template using standard Unicode, so the tab bar works with any theme. It also has a commented-out Nerd Font version.
- **`catppuccin-mocha.conf`** sets the colors, the Nerd Font tab bar icons, the title template and the theme environment variables.

To use another theme, comment out the `include themes/catppuccin-mocha.conf` line and include yours instead. To customize the tab bar, set `bell_on_tab`, `tab_activity_symbol` or `tab_title_template` in the Tab Bar section, which overrides both files.

### Session Restore

`session-autosave.py` keeps kitty's logout snapshot (`restore_session_after_logout yes`) continuously updated (5s after tab/title/command changes, and every 5 minutes for scrollback) so tabs, titles, split layouts, working directories, and scrollback restore automatically after a logout, reboot, or accidentally closing the last kitty window. Secondary kitty instances closed while another kitty is still open discard their own snapshot so new windows open cleanly.

- **Auto-resumed commands:** strictly safe interactive sessions (e.g. `claude` → `claude --resume`, `agy` → `agy --continue`, `top`/`btop`/`htop`, `lazygit`, `yazi`, `less`) restart automatically via `fish -C` after `config.fish` finishes loading.
- **Paused commands:** other active commands (e.g. `nvim`, `ssh`, package managers, pipelines) are not auto-run; instead, `restore-paused.fish` prints the command, stores it in `$KITTY_PAUSED_COMMAND`, and defines a one-shot `restore-paused` (`--clear` to dismiss) command for that tab.
- **Tmux tabs:** tabs started with `tmux-tab.sh` or `tmux` are saved as `tmux-tab.sh attach <session>` so they wait for tmux-continuum and reattach to their original session.

### Named Sessions

Save the current layout under a name and restore it later, using the same rules as the automatic snapshot (working directories, auto-resumed and paused commands, tmux reattach, scrollback). Named sessions are stored in `~/.local/share/kitty/named-sessions/<name>/` and are never touched by the autosave, so opening a new kitty window and closing the old one cannot lose them.

- **F11** opens the picker, with each session's tabs, directories, commands and the end of its active window's scrollback in the preview:
  - `enter` restores into the current OS window (an untouched shell tab the picker was opened from is replaced)
  - `alt-enter` restores into a new OS window
  - `ctrl-s` saves the current layout over the highlighted session, `alt-s` saves it under the typed name
  - typing a name that matches nothing and pressing `enter` saves the current layout under that name
  - `ctrl-x` deletes the highlighted session
- **Shift+F11** prompts for a name (defaulting to the current directory's name) and saves.

### Scrollback History

Scrollback logging comes from [Rootiest Fish](https://git.rootiest.dev/rootiest/fish-config) and is off by default. When it is on, a window or pane's scrollback is saved to `~/.terminal_history/` as it closes. The fish `smart_exit` function handles `exit` and `Ctrl+D`, and a kitty watcher (`fish-config-watcher.py`) catches the other close events, such as closing a pane via keybind or quitting kitty.

To turn it on, run these in fish:

```fish
kitty-logging install
set -U __fish_config_op_logging on
```

`kitty-logging install` links the watcher into this directory and adds it to the end of `kitty.conf`, where it runs alongside `session-autosave.py`. Restart kitty afterwards. To remove it, run `kitty-logging uninstall`.

The logs are plain text and can contain anything printed to the terminal, including secrets.

| Fish variable | Default | Description |
|---|---|---|
| `__fish_scrollback_history_dir` | `~/.terminal_history` | Directory where scrollback logs are written |
| `__fish_scrollback_history_max_files` | `100` | Maximum number of log files to retain |

Set these with `set -U`. Rootiest Fish exports them as `SCROLLBACK_HISTORY_DIR` and `SCROLLBACK_HISTORY_MAX_FILES`, which the watcher reads from the environment kitty was started with.

## Companion Tools

[Rootiest Fish](https://git.rootiest.dev/rootiest/fish-config) -
Fish shell configuration that pairs well with this kitty configuration
and the NeoVim configuration.

[Rootiest Tmux](https://git.rootiest.dev/rootiest/tmux-config) -
A tmux configuration that is designed to work with this kitty config.

[Rootiest Neovim](https://git.rootiest.dev/rootiest/neovim-config) -
A NeoVim config built to work alongside this and the fish config.

[Rootiest Iosevka Font](https://git.rootiest.dev/rootiest/rootiest-iosevka) -
A custom Iosevka font that is designed by developers, for developers.

[Nerd Fonts](https://github.com/ryanoasis/nerd-fonts) -
A collection of fonts that include many icons and glyphs that are used in this configuration.

## Dotfiles

[Rootiest Dotfiles](https://github.com/rootiest/dotfiles)

## Credits

- [kitty](https://sw.kovidgoyal.net/kitty/)
- [kitty-scrollback](https://github.com/mikesmithgh/kitty-scrollback.nvim)
- [vim-kitty-navigator](https://github.com/knubie/vim-kitty-navigator)
