#!/usr/bin/env bash
# Locked channel sign-ins in the private container "channel-keys" (keyless login, no stored key).
# usage: channel_keys.sh check | save it|es|fr | fetch
set -euo pipefail
A="--auth-mode login --account-name scaitechsvideos --only-show-errors"
C="channel-keys"

must_be_private() {
  az storage container create $A --name "$C" --public-access off --output none
  local p; p=$(az storage container show $A --name "$C" --query properties.publicAccess -o tsv)
  if [ -n "$p" ] && [ "$p" != "None" ]; then echo "::error::The container is not private: stopped"; exit 1; fi
}

case "$1" in
  check)
    must_be_private
    t=$(mktemp); echo "test, no content" > "$t"
    az storage blob upload $A -c "$C" -n _test.txt -f "$t" --overwrite true --output none
    code=$(curl -s -o /dev/null -w '%{http_code}' "https://scaitechsvideos.blob.core.windows.net/$C/_test.txt")
    az storage blob delete $A -c "$C" -n _test.txt --output none
    if [ "$code" = "200" ]; then echo "::error::A visitor can read the container: stopped"; exit 1; fi
    echo "Private storage works; a visitor without a sign-in gets $code" ;;
  save)
    [[ "$2" =~ ^(it|es|fr)$ ]] || { echo "Unknown channel"; exit 1; }
    f="$CHANNEL_KEYS/$2.json"
    if [ ! -f "$f" ]; then echo "No new sign-in to keep"; exit 0; fi
    must_be_private
    az storage blob upload $A -c "$C" -n "$2.json" -f "$f" --overwrite true --output none
    rm -f "$f"; echo "Sign-in kept in private storage" ;;
  fetch)
    mkdir -p "$CHANNEL_KEYS"
    if [ "$(az storage container exists $A --name "$C" --query exists -o tsv)" != "true" ]; then echo "No sign-in kept yet"; exit 0; fi
    for c in it es fr; do
      if [ "$(az storage blob exists $A -c "$C" -n "$c.json" --query exists -o tsv)" = "true" ]; then
        az storage blob download $A -c "$C" -n "$c.json" -f "$CHANNEL_KEYS/$c.json" --output none
      fi
    done ;;
  *) echo "usage: check | save it|es|fr | fetch"; exit 1 ;;
esac
