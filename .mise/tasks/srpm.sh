#!/bin/bash
# download sources + build src.rpm
set -euo pipefail
SPEC="$1"
SPEC_DIR=$(dirname "$(realpath "$SPEC")")
SPEC_FILE=$(basename "$SPEC")

cd "$SPEC_DIR"
spectool -g -R "$SPEC_FILE"
rpmbuild -bs --define "_srcrpmdir %{_topdir}/SRPMS" "$SPEC_FILE" 2>&1 | \
  grep '^Wrote: ' | sed 's/^Wrote: //'
