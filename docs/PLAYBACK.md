# What happens when you press PLAY?

**Question** — Can a transition to the playback screen establish that the camera read a photograph?

The screen transition alone is ambiguous. In two runs of the stock V2.9 playback path, we held the input and storage geometry constant. The control had the same formatted directory structure but no image. The other card held one 591,951-byte JPEG.

## Paired observations

| Through tick 2050 | One JPEG | Formatted empty |
| --- | ---: | ---: |
| Screen 2 commit | 1863 | 1863 |
| Completed storage reads | 78 | 71 |
| Storage writes | 0 | 0 |
| Playback file returns | 2 | 0 |
| JPEG jobs | 1 | 0 |
| Last message ID | 0 | 8 |
| Picture plane | 960 × 640 at tick 1889 | Absent |

A storage read may fetch filesystem metadata. A separate indexing pass read a prefix before playback. The two later file returns supplied **66,560 + 525,391 = 591,951 bytes**. Counting the earlier prefix again would overstate the result.

The original software handled the catalogue and playback file requests. The storage controller, interrupts, JPEG decoding, scaling and parts of the display environment were modeled. Ticks are replay positions. They cannot predict physical camera latency.

## Two checkpoints, four comparisons

For each card condition, save state before PLAY at tick 1725 or 1750. Run through tick 2050, restore the same checkpoint and repeat. Compare ordered storage reads, file results, UI events, job counts, interrupt acknowledgements and picture identity.

In the recorded study both checkpoints reproduced their corresponding runs. The interrupt acknowledgement counts were 6,337 for the photo and 6,313 for the empty card. An in-flight transfer was outside the supported checkpoint conditions.

## The overlay timing trap

A host reconstruction that uses every draw in the log can include events from a later screen. Two draws at ticks 1871 and 1905 bracketed the first picture at 1889. The later draw changed the overlay even though the picture bytes stayed fixed.

Run `python3 experiments.py` to see the cutoff on an illustrative three-event sequence. At 1889, only the 1871 draw is eligible. At 1905, both draws are eligible. Compare runs in separate time windows after a restore.

## Try to falsify the interpretation

A third comparison uses two faulty cards. A broken allocation chain yields no file bytes. Valid allocation with zeroed data supplies bytes, yet produces no picture. Recording the read status and length distinguishes these failures even when the display looks identical. A future study could compare two synthetic JPEGs with equal dimensions and different content, preserving the card layout.

Study references include E0147, E0152, E0156, E0200, E0229 and E0232. [Back to the atlas](ATLAS.md#f28).
