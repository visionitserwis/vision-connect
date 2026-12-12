# Vision Connect

Remote desktop for the customers of **Vision IT Serwis** (https://visionitserwis.pl).

Vision Connect is a **modified version of [RustDesk](https://github.com/rustdesk/rustdesk)**
(Copyright © Purslane Tech Pte. Ltd.), modified by Vision IT Serwis (Albert Jabłoński) since 13 November 2026.
It is distributed under the same licence as RustDesk, **AGPL-3.0** (see `LICENCE` in the repository root).
This repository contains the complete corresponding source of every release, including the build scripts.

You may use, copy, modify and redistribute this program under the terms of the AGPL-3.0. Nothing in our
service agreements limits these rights.

## What is changed compared to RustDesk

All changes live in the `vision/` folder and are applied to the RustDesk source at build time:

- `brand.py` – program name, icons, colours, the "About" page, and the built-in address and public key
  of the Vision Connect server (13–14.11.2026);
- `assets/` – Vision Connect icons and logos (© Vision IT Serwis; the name and logo are not covered by the AGPL);
- `patches/10_colors.py` – colours (14.11.2026);
- `patches/20_licencja.py` and `patches/vision_license.rs` – **service subscription key** (16.11.2026, wording 19.11.2026):
  unattended access with a permanent password through the Vision IT Serwis server is part of a paid service
  subscription; the program checks an RSA-signed subscription key (or a 14-day trial). The one-time password always works.
  The key concerns our service (server, installation, support), not the right to use the program;
- `patches/30_bez_konta.py` – hides the account / address book pages, the server has no accounts (18.11.2026);
- `patches/40_polityka.py` – privacy links point to https://visionitserwis.pl/vision-connect-prywatnosc/ (18.11.2026);
- `patches/50_nowa_wersja.py` – release number and a "new release available" notice read from
  https://visionitserwis.pl/vision-connect-wersja/ (nothing is downloaded automatically) (19.11.2026);
- `patches/60_bez_instalacji.py` – the program run without installation shows no "Install" card on the home page;
  unattended access is installed only by the Vision IT Serwis installer (23.11.2026, release 11);
- `patches/70_szybka_pomoc.py` – "quick help": when the program file name contains `pomoc` (e.g. `VisionConnect-pomoc.exe`)
  the program starts in the upstream incoming-only mode – a small window with the ID and the one-time password,
  no outgoing connections, no installation (24.11.2026, release 11);
  release 12 (30.11.2026): only a file name ENDING with `-pomoc` (also `-pomoc (1).exe`), the one-time password is always
  offered in quick help (the permanent password never), and closing the quick-help window ends the program completely;
- release 12 (30.11.2026), `patches/20_licencja.py`: the "Wpisz klucz" button first takes a subscription key from the
  clipboard; the key field has a fixed height;
- `make_workflow.py` – generates `.github/workflows/vision-connect.yml` (Windows x64 build only)
  from the upstream `flutter-build.yml`.

## How to build

1. Fork or clone this repository (it already contains the RustDesk source and the `vision/` folder).
2. GitHub → Actions → "Vision Connect - Windows" → Run workflow (about 40 minutes).
   The workflow runs `python vision/brand.py` (which applies every `vision/patches/NN_*.py` in order)
   and then the standard RustDesk Windows build.
3. The result is the artifact `VisionConnect-windows-x86_64` (one portable .exe in a ZIP).

To build without GitHub, run `python vision/brand.py` in the repository root and follow the RustDesk
build instructions for Windows (https://rustdesk.com/docs/en/dev/build/windows/).

## Releases

| Release | Date | Commit | SHA-256 of VisionConnect-1.5.3-x86_64.exe |
|---|---|---|---|
| 9 | 2026-11-19 | `4dd0be5` | `9b2c5c46c98a83189597f05066cae7ed8b85680b1cdf2dc06145562ca109f449` |
| 10 | 2026-11-19 | `a22ee97` | `f962fdd0950df68ba8b1de1e364674da6383d1cc85c0374a1388de67395be06f` |
| 11 | 2026-11-24 | `6d09f2d` | `9f120141cb1d24fcfd6513c426cf8ae4a7baa1c989942d798624bca5c1dcede8` |
| 12 | 2026-11-30 | `8f1baa7` | `47e159c5b9715840e7ada702347a8466d3f6c5b9ae90c3a6d03e5897ea8f85f8` |

The release number is shown in the program: Settings → About ("Wydanie N").

### How to publish a GitHub release (so the website button keeps working)

The website button points to `releases/latest/download/VisionConnect-pomoc.exe`. GitHub treats the
newest normal release as "latest", so a Mac or test release created without care takes that place and
the button returns 404. Always create such releases as a pre-release, or with `make_latest=false`
(API) / `--latest=false` (gh). Only a Windows release that contains `VisionConnect-pomoc.exe` may be "latest".

Release 14 (2026-12) is the test build on RustDesk 1.5.5 (Windows, macOS Apple Silicon, macOS Intel);
it is published only as a pre-release until it is tested and approved.

## Server

The rendezvous / relay server is the unmodified RustDesk Server (hbbs / hbbr 1.1.16, AGPL-3.0,
https://github.com/rustdesk/rustdesk-server), installed from the official packages.

Contact: Vision IT Serwis, tel. +48 600 800 642, visionitserwis@gmail.com
