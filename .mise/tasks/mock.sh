#!/bin/bash
# rebuild src.rpm in mock
set -euo pipefail
SRPM="$1"
CHROOT="${2:-${MOCK_CHROOT:-fedora-43-x86_64}}"
exec sudo mock -r "$CHROOT" --enable-network "$SRPM"
