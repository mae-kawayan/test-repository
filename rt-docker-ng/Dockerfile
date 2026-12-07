ARG BASE_IMAGE
FROM ${BASE_IMAGE}

USER root
RUN apt-get update \
 && apt-get install -y --no-install-recommends lseed-no-such-package-xyz \
 && rm -rf /var/lib/apt/lists/*
USER 61000:61000
