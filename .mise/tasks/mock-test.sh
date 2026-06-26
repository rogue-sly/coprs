#!/bin/bash
# combine srpm.sh and mock.sh
set -euo pipefail
SPEC="$1"
CHROOT="${2:-${MOCK_CHROOT:-fedora-43-x86_64}}"
SRPM=$(mise r srpm "$SPEC" | tail -1)
exec mise r mock "$SRPM" "$CHROOT"
