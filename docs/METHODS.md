# How to read and reproduce the research

## Three levels of reproducibility

1. **Anyone with Python** can query the atlas, check its consistency and run the synthetic exercises. The test suite checks the public tools and arithmetic.
2. **Researchers with a local update** can check whether their file matches the study's container fingerprint. An exact match helps compare like with like. It says nothing about installation safety.
3. **Independent experimental replication** requires your own authorized materials and setup. The original lab's source, hardware traces, binary images and private fixtures are excluded. The chapter controls specify comparisons that another group can design independently.

## Identify a study input

The study covered the first-generation DC-S5, platform MC801, firmware V2.9. The S5 II and S5 IIX are outside scope. Use the update container itself. A ZIP, a component and a whole update each have different hashes.

```sh
python3 atlas.py identify /path/outside/repository/update.bin
```

The tool streams a local file in read-only mode. It prints only the match result. Exit codes are 0 for a match, 1 for a different file and 2 for an unreadable input. The [index](../data/atlas.json) contains the expected SHA-256. No update is fetched, extracted, modified or sent anywhere.

## Read the evidence

Each F number is a subsystem identifier. E numbers identify research observations in the underlying study. They are searchable cross-references in this public summary. Raw lab records are private. The method label describes the main observation. A chapter may also describe an independent control.

| Method | Meaning | Important limitation |
| --- | --- | --- |
| Replay | Original instructions ran in a bounded offline experiment with modeled inputs | Peripheral behavior may have been supplied by the model |
| Archive | The result comes from previously recorded media | File contents cannot establish the sequence of internal events |
| Static | The result comes from declarations or comparisons of stored data | A declared mode may have additional runtime conditions |

A demonstrated role has an observed reader, producer or loader and a comparison. Structural roles include directories, links and empty slots. For an inferred role we can suggest a relationship but need a distinguishing observation. For an open role even that relationship is unsettled. Roles are counted once. A component may serve multiple subsystems.

## Repeat the synthetic checks

```sh
python3 experiments.py
python3 atlas.py query E0159
python3 -m unittest discover -s tests -v
```

The first exercise filters a short list of draw events by the picture tick. The second calculates the first three row starts for each plane, given its stride. These examples contain no instructions or bytes from a camera. They demonstrate two sources of error that can change an interpretation.

## Compare a look

```sh
python3 look_compare.py
```

This writes `build/look-comparison.html`. Open it in a browser and drag across the picture to compare a drawn scene with the same scene after a 17-point color grid. The page works offline. Both the scene and the look are synthetic, so it demonstrates the grid arithmetic and leaves camera color and live view uncalibrated.

To challenge a claim, include the model, revision, input class, observable endpoint, control and first divergence. A mismatch can be a useful result. See [contribution guidance](../CONTRIBUTING.md).
