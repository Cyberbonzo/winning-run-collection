#!/usr/bin/env bash
set -eu
cd "$(dirname "$0")/stage"
exec 9>.collection.lock
flock -n 9 || exit 1
exec ./launcher
