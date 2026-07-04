#!/bin/bash
# Hardened: fail fast, safe field splitting, trusted PATH, restrictive umask.
set -euo pipefail
IFS=$'\n\t'
export PATH="/usr/local/sbin:/usr/local/bin:/usr/sbin:/usr/bin:/sbin:/bin"
umask 077

docker compose down
