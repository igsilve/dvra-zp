#!/bin/bash
# Hardened: fail fast, safe field splitting, trusted PATH, restrictive umask.
set -euo pipefail
IFS=$'\n\t'
export PATH="/usr/local/sbin:/usr/local/bin:/usr/sbin:/usr/bin:/sbin:/bin"
umask 077

# Resolve this script's directory instead of relying on CWD / a relative path.
script_dir="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"

"${script_dir}/start_app.sh" -d
docker compose exec web python3 game.py
