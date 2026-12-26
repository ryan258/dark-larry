#!/bin/zsh
set -eu
engine="$HOME/Applications/renpy-8.6.2-sdk/renpy.app/Contents/MacOS/renpy"
if [[ ! -x "$engine" ]]; then
    print -u2 "Dark Larry needs Ren'Py 8.6.2. See README.md for the SDK location."
    exit 1
fi
exec "$engine" "${0:A:h}"
