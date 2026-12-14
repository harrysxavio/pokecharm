#!/usr/bin/env bash
# Descarga reproducible del motor MIT; no compila ni flashea automáticamente.
set -euo pipefail
cd "$(dirname "$0")/.."
dest=vendor/ESP32Watch-Pet
sha=d1027771408a7aec673f89024a13e8c8109a9f11
mkdir -p vendor
if [ ! -d "$dest/.git" ]; then
  git clone https://github.com/Sethyrus/ESP32Watch-Pet.git "$dest"
fi
if [ -n "$(git -C "$dest" status --porcelain)" ]; then
  echo "Hay cambios locales; no se sobrescribirán." >&2
  exit 1
fi
git -C "$dest" fetch origin "$sha"
git -C "$dest" checkout --detach "$sha"
git -C "$dest" submodule update --init --recursive
git -C "$dest" rev-parse HEAD
