# Contributing to the atlas

The easiest contribution is a better control. Start with a question in the [atlas](docs/ATLAS.md) and describe the observation that would distinguish two possible explanations.

## Reporting results

Use the research observation issue template. Give the model, firmware revision, chapter, method, changed variable, fixed conditions, measured result, control and remaining uncertainty. Clearly distinguish physical observations, replay, model output and inference. For a different body or revision, keep a separate record.

Only contribute material you can share under the [project license](LICENSE). Read the [material policy](THIRD-PARTY-MATERIAL.md). Use synthetic data for examples. Keep local source material, personal data and device identifiers outside the checkout. If you see sensitive material, follow [private reporting guidance](SECURITY.md).

## Editing

Run the following from the root with Python 3.11 or newer. No dependency installation is needed.

1. Edit `data/atlas.json` for chapter changes. Preserve existing chapter IDs. Coordinate evidence IDs with the maintainer. Cite the public discussion for new evidence in the change description.
2. Run `python3 atlas.py render > docs/ATLAS.md` and review the diff.
3. Run `python3 atlas.py check` and `python3 -m unittest discover -s tests -v`.
4. For a tool change, include a positive test and a case that should fail. State the smallest claim your test supports.
5. Check every changed file and the commit history of your branch before opening a pull request. Never commit a private input even temporarily.

The public test suite checks structure and examples. A maintainer still needs to assess whether the evidence supports a proposed claim.
