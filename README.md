# Artifacts for “Crafting Data-Grounded Environmental Constraints via LLM-Symbolic Stepwise Refinement”

This directory contains the implementations and experimental materials accompanying the paper.
We use `C2S` for $\mathrm{C}^2\mathrm{S}$ in commands, directory names, and generated files.

## Directory Structure

- `implementations/` provides the implementations of C2S and the two baselines, AR+ and LLM-Direct, together with the inputs for the taxi application.
  For detailed instructions on running each approach, see [`implementations/README.md`](implementations/README.md).
- `evaluation/` provides the experimental setup, synthesized constraints, results, and analysis scripts for RQ1–RQ3, as well as the constraints and expert review from the mobile communication case study.
  For details on the reported results and instructions on running the analysis scripts, see [`evaluation/README.md`](evaluation/README.md).

You can inspect the reported results directly in `evaluation/` and run the synthesis approaches to create new outputs under `implementations/` without affecting our reported results.

## Additional Supplements

- The [complete constraint template grammar](implementations/modules/invention/grammars.py) and [prompts](implementations/README.md#grammar-and-prompts) are provided in the source files for C2S and LLM-Direct.
- The [evaluation guide](evaluation/design_and_setup/RQ1/effectiveness_quality/Constraint_Quality_Evaluation_Guide.pdf) and [raw ratings](evaluation/results/RQ1/effectiveness_quality/rating_results/) document the human evaluation of constraint quality in RQ1.

## Downloading the RQ3 Constraint-Checking Results

We use [Git LFS](https://git-lfs.com/) to store `evaluation/outputs/checker_outputs.zip` (579 MiB).
You need this archive only to recompute AUPRC for RQ3. The [included AUPRC results](evaluation/results/RQ3/AUPRC/) are sufficient to regenerate the RQ3 figure and tables.

To download the archive automatically with `git clone` and `git pull`, [install Git LFS](https://docs.github.com/en/repositories/working-with-files/managing-large-files/installing-git-large-file-storage) and run `git lfs install` once before cloning.
If you already cloned the repository without Git LFS, install it and run the following commands from the repository root.

```sh
git lfs install
git lfs pull
```

## Environment Setup

Both directories share the Python environment specified by [`.python-version`](.python-version), [`pyproject.toml`](pyproject.toml), and [`uv.lock`](uv.lock).
The artifacts require Python 3.12.12 or a later 3.12 release.

With `uv` installed, run the following commands from this directory to set up the environment with Python 3.12.12 and the dependency versions recorded in the lock file.

```sh
uv python install 3.12.12
uv sync --locked
```

You can skip the first command if Python 3.12.12 is already installed.
