#!/bin/sh
set -eu
cd "$(dirname "$0")"
chmod 755 package/usr/bin/macair-temperatur package/usr/lib/macair/fan package/usr/lib/macair/turbo
python3 tests/check.py
dpkg-deb --root-owner-group -Zxz --build package MacAir-Control-5.deb
sha256sum MacAir-Control-5.deb > SHA256SUMS
