# LUMIX S5 Research

**Panasonic DC-S5 · MC801 · firmware V2.9**

An independent field guide to the original S5 for photographers, emulator authors and camera researchers.

When you press PLAY on an empty card, the camera still does a surprising amount of work. In a controlled replay we counted **71 storage reads, zero picture files and zero writes**. With one JPEG, the camera made 78 storage reads and requested a picture. [Follow the experiment](docs/PLAYBACK.md) from the button press to the display.

| Start here | What you can explore |
| --- | --- |
| [Architecture](docs/ARCHITECTURE.md) | How boot, controls, imaging and playback fit together |
| [Research atlas](docs/ATLAS.md) | 14 chapters with observations, controls and unanswered questions |
| [Photo Styles and live view](docs/COLOR.md) | Why two apparently identical preview formats need different handling |
| [Reproduce the examples](docs/METHODS.md) | Run two synthetic exercises, compare a look on a synthetic still or identify a local V2.9 file |
| [Research roadmap](ROADMAP.md) | Pick an experiment and see what would count as evidence |

## The goal

Add what the S5 lacks, starting with my own LUTs in Photo Styles and an accurate live view, through an SD card add-on that leaves Panasonic's firmware in charge.

This is the aim. No such add-on exists yet, and [what remains open](#what-the-evidence-covers) is listed below.

## Try it in a minute

Python 3.11 or newer. Everything here runs offline with the standard library. The first four commands need only this checkout.

```sh
python3 atlas.py query playback
python3 experiments.py
python3 atlas.py check
python3 -m unittest discover -s tests -v
```

Try another topic such as `grain`, `F31` or `E0159`. You can also browse the [machine-readable index](data/atlas.json).

Researchers who already have a copy of the original update can optionally compare its SHA-256 with the study reference. Keep your file outside this checkout.

```sh
python3 atlas.py identify /path/to/your/local/update.bin
```

## What the evidence covers

The underlying inventory has **48 container entries and 990 filesystem paths**. Of these 1,038 roles, 26 have demonstrated behavior, 360 have a structural explanation, 573 are inferred and 79 remain open. Those are counts of roles. They cannot measure the fraction of camera functionality reproduced.

This first public edition presents selected findings from a larger local study. Each chapter states what was observed, what changed in a comparison and where the evidence ends. Original firmware replays require a separate private setup. The included exercises illustrate the reasoning with synthetic inputs.

The project has no installable camera firmware. Nova is an independent preview prototype studied alongside stock behavior. Full stock boot, capture, recording, camera-side custom looks and live-view color accuracy remain open.

## Why I started this

I want to bring my own LUTs into Photo Styles on the first-generation S5 and trust the preview when taking a still. [NOVA by frxncyyy](https://github.com/frxncyyy/nova) for the GX80, GX85 and GX7 Mark II inspired this work. Thanks to the NOVA contributors for sharing their research. The S5 study is independent, and its local prototype has no official connection to NOVA.

[Read the first release announcement](https://github.com/Javo-TT/lumix-s5-research/releases/tag/v0.1.0).

## Participate

Read [how to contribute](CONTRIBUTING.md) and the [material policy](THIRD-PARTY-MATERIAL.md) before opening an issue. Please share summaries and synthetic examples only. Keep firmware, vendor code, keys, photographs and device identifiers private.

This is an independent research project with no Panasonic affiliation or endorsement. The [MIT license](LICENSE) covers this project's own public work. See the [release notes](CHANGELOG.md).
