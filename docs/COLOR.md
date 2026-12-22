# Why live preview needs its own color evidence

A photograph that looks right after processing can still have an inaccurate preview. We treat Photo Style settings, a stored picture, remote JPEG, HDMI, the rear LCD and the viewfinder as distinct outputs.

## The same selector can describe different layouts

In the V2.9 descriptor study, bounded runs used synthetic frame metadata. The experiment tracked job fields. It supplied no sensor pixels.

| Mode | Visible size | Input pitch in bytes | Selector | Two byte strides |
| --- | --- | ---: | ---: | --- |
| 0 | 640 × 480 | 640 | 2 | 640 / 320 |
| 1 | 640 × 480 | 640 | 3 | 640 / 320 |
| 2 | 640 × 480 | 640 | 3 | 1280 / 1280 |
| 2 | 320 × 240 | 384 | 3 | 768 / 768 |

Compare modes 0 and 1. The selector changes while the strides stay fixed. Compare modes 1 and 2. Now the selector stays fixed while the strides change. For the padded case the second address advances 384 bytes, even though only 320 pixels are visible on a row.

Run `python3 experiments.py`. In the first mode with selector 3, the second plane starts rows at relative offsets 0, 320 and 640. In the second mode those starts become 0, 1280 and 2560. Using the wrong row step will misread the frame before any color transform begins.

## A Photo Style setting is one stage of the pipeline

A stored grain level can persist when the enable decision changes. We observed the settings handoff into a still-image job. The next experiment needs to establish which outputs actually carry that effect. Likewise, a local LUT demonstration establishes that the host can render the look. It leaves the live display pipeline uncalibrated. [Compare a synthetic look](METHODS.md#compare-a-look) to see that host-side step by itself.

## A useful comparison protocol

1. Keep the scene, exposure, white balance, framing and camera style fixed. Record the output route and dimensions.
2. Check two independently acquired repeats before comparing any proposed transform. Report the repeat error.
3. Separate geometric alignment from color scoring. Use only overlapping pixels for translations and report the overlap size.
4. Record the range, matrix, transfer and any conversion. Missing or contradictory settings restrict the result to geometry.
5. Freeze the transform before checking a held-out scene. Report each output separately. Keep the original media local.

Study references include E0013, E0015, E0159, E0164, E0165, E0227, E0230 and E0232. [Back to preview](ATLAS.md#f31).
