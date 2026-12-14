#!/usr/bin/env bash
# Copyright (c) 2026 Rootiest
# SPDX-License-Identifier: AGPL-3.0-or-later

# Named kitty sessions: save the current layout under a name, restore it later.
#
#   named-session.sh pick ORIGIN_ID   fzf picker: restore, save, delete (runs in an overlay)
#   named-session.sh save ORIGIN_ID   prompt for a name and save the current layout (runs in an overlay)
#   named-session.sh list             session list used by the picker
#   named-session.sh preview NAME     tab summary and scrollback used by the picker
#
# Saving and restoring run inside kitty (named_session.py) with the same rules
# as the automatic snapshot from session-autosave.py.

set -u

sessions_dir="${XDG_DATA_HOME:-$HOME/.local/share}/kitty/named-sessions"
kitten_py="$HOME/.config/kitty/named_session.py"

clean_name() {
	local name=${1//\//_}
	name=$(sed 's/^[[:space:]]*//;s/[[:space:]]*$//' <<<"$name")
	case $name in '' | . | ..) return 1 ;; esac
	printf '%s' "$name"
}

list_sessions() {
	[ -d "$sessions_dir" ] || return 0
	local meta
	for meta in "$sessions_dir"/*/meta.json; do
		[ -e "$meta" ] && cat "$meta"
	done | jq -rs --arg home "$HOME" '
		sort_by(-.saved_at)[]
		| [ .name,
		    "\(.num_tabs)t \(.num_windows)w",
		    (.saved_at | localtime | strftime("%Y-%m-%d %H:%M")),
		    ([.tabs[].windows[0].cwd // empty] | unique | join(" "))
		  ] | @tsv' |
		column -t -s $'\t' -o $'\t'
}

preview_session() {
	local dir="$sessions_dir/$1"
	[ -f "$dir/meta.json" ] || return 0
	jq -r '
		.tabs | to_entries[] |
		"\u001b[1;36m\(.key + 1): \(.value.title // "")\u001b[0m  \u001b[90m(\(.value.layout))\u001b[0m",
		(.value.windows[] | "   \u001b[34m\(.cwd)\u001b[0m\(if .cmd != "" then "  \u001b[33m\(.cmd)\u001b[0m" else "" end)")
	' "$dir/meta.json"
	local wid
	wid=$(jq -r '.active_window_id' "$dir/meta.json")
	if [ -f "$dir/scrollback/$wid" ]; then
		printf '\n\033[90m── active window ──\033[0m\n'
		tail -n 40 "$dir/scrollback/$wid" | tr -d '\r'
	fi
}

run_in_kitty() {
	kitten @ action --no-response kitten "$kitten_py" "$@"
}

save_as() {
	# save_as NAME: save every window except this overlay
	run_in_kitty save "$1" "${KITTY_WINDOW_ID:-}"
	printf 'Saved session \033[1m%s\033[0m\n' "$1"
	sleep 0.6
}

cmd_save() {
	local name default
	default=$(basename -- "$(kitten @ ls --match "id:$1" | jq -r '.[0].tabs[0].windows[0].cwd // empty')")
	read -re -p 'Save session as: ' -i "$default" name || return
	name=$(clean_name "$name") || return
	if [ -d "$sessions_dir/$name" ]; then
		read -rn1 -p "Session '$name' exists. Overwrite? [y/N] " ans
		echo
		[[ $ans == [yY] ]] || return
	fi
	save_as "$name"
}

cmd_pick() {
	local origin=$1 out query key sel name
	out=$(list_sessions | fzf \
		--prompt='session> ' \
		--header='enter: restore here · alt-enter: new window · ctrl-s: save over · alt-s: save as typed · ctrl-x: delete
no match + enter: save current layout with that name' \
		--header-first \
		--delimiter=$'\t' \
		--print-query \
		--expect=alt-enter,ctrl-s,alt-s \
		--with-shell='bash -c' \
		--reverse \
		--preview="$0 preview \"\$(sed 's/[[:space:]]*\$//' <<<{1})\"" \
		--preview-window='right,60%' \
		--bind="ctrl-x:execute-silent(rm -rf -- \"$sessions_dir/\$(sed 's/[[:space:]]*\$//' <<<{1})\")+reload($0 list)")
	query=$(sed -n 1p <<<"$out")
	key=$(sed -n 2p <<<"$out")
	sel=$(sed -n 3p <<<"$out")
	[ -n "$sel" ] && name=$(cut -f1 <<<"$sel" | sed 's/[[:space:]]*$//')
	case $key in
	alt-s)
		name=$(clean_name "$query") && save_as "$name"
		;;
	ctrl-s)
		[ -n "${name:-}" ] && save_as "$name"
		;;
	alt-enter)
		[ -n "${name:-}" ] && run_in_kitty restore "$name" window
		;;
	*)
		if [ -n "${name:-}" ]; then
			run_in_kitty restore "$name" here "$origin"
		elif name=$(clean_name "$query"); then
			save_as "$name"
		fi
		;;
	esac
}

case "${1:-}" in
pick) cmd_pick "${2:-0}" ;;
save) cmd_save "${2:-0}" ;;
list) list_sessions ;;
preview) preview_session "${2:?name required}" ;;
*)
	echo "usage: $0 pick ORIGIN_ID|save ORIGIN_ID|list|preview NAME" >&2
	exit 2
	;;
esac
