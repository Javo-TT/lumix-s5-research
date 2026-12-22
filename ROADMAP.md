# Research roadmap

## First contributions

| Question | Useful contribution | Acceptance check |
| --- | --- | --- |
| [F28](docs/ATLAS.md#f28) · Overlay order | A synthetic sequence with two picture ticks and multiple draws per tick | Each reconstruction excludes future draws and preserves same-tick order |
| [F31](docs/ATLAS.md#f31) · Row layout | An example with padding at the end of each row | The second row begins at the declared stride and padding stays outside visible pixels |
| [F34](docs/ATLAS.md#f34) · Declared modes | A schema for describing one mode and a separate observed result | Missing completion stays unknown and duplicated menu lists count once |
| [F35](docs/ATLAS.md#f35) · Storage | A synthetic table comparing short, missing and corrupt data | Successful reads and display success remain separate fields |

## Larger questions

- Connect the startup experiments and account for the difference between cold boot and resume.
- Follow one naturally accepted photo request through frame ownership and each output. Contrast it with early release.
- Establish how a selected recording mode relates to timing, video, audio and final file completion.
- Compare preview and stored color on separate held-out scenes.
- Improve the classification of the 652 unresolved roles. Require a distinguishing observation before changing a classification.

The public release schedule is independent of the physical camera validation schedule. Running on the camera is the long-term aim. Installation is not a milestone of this research release.
