#!/bin/bash
# Hardened: fail fast, safe field splitting, trusted PATH, restrictive umask.
set -euo pipefail
IFS=$'\n\t'
export PATH="/usr/local/sbin:/usr/local/bin:/usr/sbin:/usr/bin:/sbin:/bin"
umask 077

mkdir -p postgres_data

# Quote the optional argument to avoid word-splitting/command injection.
if [ "$#" -ge 1 ]; then
    docker compose up "$1"
else
    docker compose up
fi
