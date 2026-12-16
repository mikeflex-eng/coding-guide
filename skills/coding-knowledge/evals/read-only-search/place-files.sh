#!/usr/bin/env bash
set -eu
mkdir -p archive
cp -R "$(dirname "$0")/files/." archive/
