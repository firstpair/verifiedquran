#!/bin/bash
# Run a command in the local AnTT worker container over a fresh copy of the
# working tree. The container has no network. It builds its own Linux Lean
# objects under /work, apart from the Mac build in .lake.
#
#   scripts/worker.sh up                 create the container if absent
#   scripts/worker.sh sync               copy sources, registers and scripts in
#   scripts/worker.sh run COMMAND...     run COMMAND in /work/src
set -euo pipefail
cd "$(dirname "$0")/.."
name=${QURAN_WORKER:-quran-antt}
image=${QURAN_WORKER_IMAGE:-verifiedquran-antt:lean4.35.0-3237c14}
case ${1:-} in
up)
  docker inspect "$name" >/dev/null 2>&1 || docker run -d --name "$name" --platform linux/amd64 \
    --network none --cpus "${QURAN_WORKER_CPUS:-8}" --memory "${QURAN_WORKER_MEMORY:-14g}" \
    -v verifiedquran-work:/work "$image" >/dev/null
  docker start "$name" >/dev/null
  docker exec -u 0 "$name" chown verifier:verifier /work;;
sync)
  COPYFILE_DISABLE=1 tar --no-xattrs -cf - --exclude .lake --exclude __pycache__ VerifiedQuran VerifiedQuran.lean \
    lakefile.toml lean-toolchain statements index/names.json scripts AnTT/worker AnTT/collect.py AnTT/replay.py AnTT/batches AnTT/store |
    docker exec -i "$name" sh -c 'mkdir -p /work/src && cd /work/src && rm -rf VerifiedQuran statements scripts AnTT/worker AnTT/collect.py AnTT/replay.py && tar -xf -';;
run)
  shift
  docker exec -w /work/src "$name" "$@";;
*) sed -n '2,9p' "$0"; exit 2;;
esac
