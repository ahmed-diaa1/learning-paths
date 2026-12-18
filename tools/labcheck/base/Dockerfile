# The pinned base image for labcheck.
#
# The labs were recorded on Ubuntu 22.04 as a normal user with uid 1000. This
# image is that, and nothing else: the same release, the same tools, the same
# uid, so a run on any machine gives the same answer.
#
# Build it with docker:
#     docker build -t learning-paths-labcheck:22.04 tools/labcheck/base
# or without docker, into a root filesystem directory, with build-base.sh.
FROM ubuntu:22.04

ENV DEBIAN_FRONTEND=noninteractive

RUN apt-get update && apt-get install -y --no-install-recommends \
        procps iproute2 util-linux kmod systemd sudo python3 lsof net-tools \
        iputils-ping curl less ca-certificates \
    && rm -rf /var/lib/apt/lists/*

RUN useradd -m -u 1000 -s /bin/bash lab

USER lab
WORKDIR /home/lab
