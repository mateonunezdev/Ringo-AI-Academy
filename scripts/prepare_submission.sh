#!/usr/bin/env bash
set -euo pipefail

repo_root="$(git rev-parse --show-toplevel)"
bundle_path="$repo_root/project"
staging_path="$(mktemp -d "${TMPDIR:-/tmp}/ringo-academy-project.XXXXXX")"

cleanup() {
  if [[ -d "$staging_path" ]]; then
    find "$staging_path" -depth -delete
  fi
}
trap cleanup EXIT

git -C "$repo_root" archive HEAD | tar -x -C "$staging_path"

if [[ -e "$bundle_path" ]]; then
  if command -v gio >/dev/null 2>&1; then
    gio trash "$bundle_path"
  else
    printf 'Refusing to replace existing %s without a recoverable trash command.\n' "$bundle_path" >&2
    exit 1
  fi
fi

mv "$staging_path" "$bundle_path"
trap - EXIT

cat <<'NOTICE'
Prepared ./project from the current committed revision.
This is a staging bundle, not authorization to submit it.
Replace the README video placeholder and obtain the documented owner confirmations first.
NOTICE
