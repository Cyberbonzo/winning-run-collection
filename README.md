# Winning Run Collection

Build three Winning Run arcade titles for Linux with one controller-driven selector. Local translation from your own System 21 dumps.

**In progress** · Linux x86-64 · ROG Ally / Bazzite

## Getting started

Use your own game files. Keep originals outside this checkout and use a private directory for the build. Start in a Linux terminal.

~~~sh
git clone https://github.com/Cyberbonzo/winning-run-collection.git
cd winning-run-collection
~~~

## Game sets

| Game | User-supplied archive |
| --- | --- |
| Winning Run (1988) | `winrun.zip` |
| Winning Run Suzuka Grand Prix (1989) | `winrungp.zip` |
| Winning Run ’91 (1991) | `winrun91.zip` |

Place all three ZIP files in one folder. If they lack the shared C65 chips, add your own `namcoc65.zip` there. The verifier checks the individual chips by SHA-256 and prepares clean local sets. It writes only to `private/roms/`.

## Build and play

Use Python 3.10+, Bash, Git, GCC, pkg-config, CMake, SDL2 and OpenGL development files. Install Java 21 and Ghidra 12.1.4 for translation. The tools directory below must contain `ghidra_12.1.4_PUBLIC/` and a writable `work/` directory. Use a path without spaces.

~~~sh
bash build.sh /path/to/sets --verify-only
export N22TOOLS=/absolute/path/to/tools
bash build.sh /path/to/sets
bash play.sh
~~~

The build fetches [namco2x-decompile-custom](https://github.com/andrewmac1111/namco2x-decompile-custom/tree/86460de0b3651b75d627365ccc18dd81bd3af89c). It patches the selector and host, invokes the System 21 translator for each set, then assembles the collection in `stage/`. Each game has its own settings and calibration. Use `--launcher-only` in place of `--verify-only` to build just the selector after verification.

On first use, enter the cabinet test menu and run Adjustment Controls in each game with the wheel centered and both pedals released. Keep the local NVRAM files. If you move the folder, regenerate the absolute program paths in `stage/launcher.cfg` by moving that file aside and running `python3 stage.py`.

| Action | Gamepad |
| --- | --- |
| Choose / launch / back | D-pad / A / B |
| Coin / start | View / Menu |
| Accelerate / brake | RT / LT |
| Downshift / upshift | LB / RB |
| Options / return to selector | R3 / hold Y for one second |

Optional local previews use `stage/logos/<set>-track.png`. A text fallback works without previews. Race defaults request 1920 × 1080 and 16:9 with 60 Hz presentation. Some 2D screens keep the arcade layout.

## Verification

All three sets and their firmware passed verification. A freshly compiled selector detected the three existing Linux builds on the Ally. The full Ghidra translation was not repeated for this publication. The upstream game builds, graphics, calibration and firmware stay local.

## Publishing and support

Keep generated programs, extracted assets, saves, logs and images on your machine. Report the revision, build step, controller model and a short description of the problem. Remove personal paths from error messages.

The public tree is restricted by `publish-manifest.json`. Run `python3 audit.py` in a Git checkout to check the staged files and reachable history. A source change requires review and an updated SHA-256 digest in that manifest. Use UTF-8 and LF. The audit runs without game data.

This is an independent project. Game names identify compatible releases. Upstream software and user-supplied data retain their respective terms.
