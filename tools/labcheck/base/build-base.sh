#!/bin/sh
# Build the pinned base root filesystem without docker.
#
# Downloads the same Ubuntu 22.04.5 base tarball the image is built from,
# unpacks it, and installs the same package list through bubblewrap, because a
# normal user cannot chroot. The result is a directory that labcheck can use:
#
#     ./tools/labcheck/base/build-base.sh /var/tmp/labcheck-base
#     python3 tools/labcheck/labcheck.py run --image /var/tmp/labcheck-base/rootfs
#
# The directory is about 600MB and is not committed to this repository.
set -eu

DEST=${1:-/var/tmp/labcheck-base}
URL=https://cdimage.ubuntu.com/ubuntu-base/releases/22.04/release/ubuntu-base-22.04.5-base-amd64.tar.gz

mkdir -p "$DEST"
cd "$DEST"

if [ ! -f ubuntu-base.tar.gz ]; then
  echo "downloading $URL"
  curl -sL -o ubuntu-base.tar.gz "$URL"
fi

rm -rf rootfs
mkdir -p rootfs
echo "unpacking"
tar -xzf ubuntu-base.tar.gz -C rootfs

echo "installing the package list"
bwrap --unshare-user --uid 0 --gid 0 \
      --bind "$DEST/rootfs" / \
      --proc /proc --dev /dev \
      --ro-bind /etc/resolv.conf /etc/resolv.conf \
      --chdir /root -- /bin/bash -c '
set -eu
export DEBIAN_FRONTEND=noninteractive
echo "APT::Sandbox::User \"root\";" > /etc/apt/apt.conf.d/99sandbox
apt-get update -qq
apt-get install -y -qq --no-install-recommends \
    procps iproute2 util-linux kmod systemd sudo python3 lsof net-tools \
    iputils-ping curl less ca-certificates
useradd -m -u 1000 -s /bin/bash lab
'

echo "done: $DEST/rootfs"
