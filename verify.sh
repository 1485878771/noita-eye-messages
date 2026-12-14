#!/usr/bin/env bash
# Run the original scripts on a disposable copy. Never overwrite research inputs.
set -euo pipefail
cd "$(dirname "$0")"
case "${1:-}" in
  ""|--quick|--full|--check) ;;
  *) echo 'Usage: bash verify.sh [--check|--quick|--full]' >&2; exit 2 ;;
esac
work=$(mktemp -d)
trap 'rm -rf -- "$work"' EXIT
cp -R round-03 "$work/"
cd "$work/round-03"
sha256sum --quiet -c SHA256SUMS
if [[ "${1:-}" == --check ]]; then
    for s in rebuild verifydp stats check; do python3 "$s.py"; done
else
    bash run.sh "$@"
fi
