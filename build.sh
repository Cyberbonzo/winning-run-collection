#!/usr/bin/env bash
set -euo pipefail
roms=$(realpath "${1:?Pass the folder containing the three arcade sets}")
cd "$(dirname "$0")"
python3 verify.py "$roms"
if [[ ${2:-} == --verify-only ]]; then exit 0; fi
pin=86460de0b3651b75d627365ccc18dd81bd3af89c
if [[ ! -d source ]]; then
    git clone --no-checkout https://github.com/andrewmac1111/namco2x-decompile-custom.git source
    git -C source checkout --detach "$pin"
fi
[[ $(git -C source rev-parse HEAD) == "$pin" ]] || exit 1
if [[ ! -f source/.collection-ready ]]; then
    git -C source diff --exit-code HEAD -- launcher/src engine/ss22_host.c
    python3 collection-patch.py
    python3 selector.py
    touch source/.collection-ready
fi
cmake -S source/launcher -B source/launcher/build
cmake --build source/launcher/build --target launcher -j2
mkdir -p stage/logos
cp source/launcher/build/launcher stage/
cp -r source/launcher/build/fonts stage/
for id in winrun winrungp winrun91; do
    if [[ -f source/launcher/logos/$id.png ]]; then cp "source/launcher/logos/$id.png" stage/logos/; fi
done
if [[ ${2:-} == --launcher-only ]]; then exit 0; fi
: "${N22TOOLS:?Set N22TOOLS to the absolute Ghidra tools directory}"
for id in winrun winrungp winrun91; do
    bash source/winrun/build.sh "$id" "private/roms/$id.zip" private/roms/namcoc65.zip
done
python3 stage.py
