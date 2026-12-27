# Implementations

This directory provides the implementations of $\mathrm{C}^2\mathrm{S}$ (C2S), AR+, and LLM-Direct.

## Directory Structure

- [`inputs/`](inputs/) contains the inputs to the constraint synthesis approaches.
  - [`taxi/`](inputs/taxi/) corresponds to the taxi application, our experimental subject in RQ1–RQ3. All three approaches use the context sequence ([`5000.csv`](inputs/taxi/5000.csv)). C2S and LLM-Direct also use the environment statement ([`environment_statement.txt`](inputs/taxi/environment_statement.txt)), context schema ([`context_schema.toml`](inputs/taxi/context_schema.toml)), and few-shot examples ([`few-shots/`](inputs/taxi/few-shots/)).
  - **The taxi context sequence has been obfuscated to protect privacy.**
- [`modules/`](modules/) contains the source code for C2S and the two baselines.
  - [`invention/`](modules/invention/) implements intent and semantics generation (Stage 1) and constraint template synthesis (Stage 2) in C2S.
  - [`instantiation/`](modules/instantiation/) implements parameter instantiation (Stage 3) in C2S.
  - [`baselines/`](modules/baselines/) contains the implementations of [AR+](modules/baselines/ar_plus/) and [LLM-Direct](modules/baselines/llm/).
  - [`utils/`](modules/utils/) provides utilities for processing contexts, loading predicates, and extracting constraints.

## Grammar and Prompts

- [`modules/invention/grammars.py`](modules/invention/grammars.py) defines the constraint template grammar shared by C2S and LLM-Direct.
- [`modules/invention/inventor/prompts.py`](modules/invention/inventor/prompts.py) contains the prompts both approaches use to generate the constraint intent, semantics, logical structure, and predicates. It also contains the C2S system prompt and the prompts for unit validation.
- [`modules/baselines/llm/prompts.py`](modules/baselines/llm/prompts.py) contains the LLM-Direct system prompt and the prompts for parameter instantiation.
- [`modules/baselines/llm/grammar.py`](modules/baselines/llm/grammar.py) defines the grammar LLM-Direct uses to validate predicates after parameter instantiation.

## Getting Started

Follow the [environment setup instructions](../README.md#environment-setup), then enter this directory.

```sh
cd implementations
```

Run all subsequent commands from here.

### LLM Configuration

C2S and LLM-Direct require an API key for DeepSeek or OpenRouter. For [AR+](#ar), skip this step.

- For DeepSeek, replace `<model_id>` and `<api_key>` with your model ID and API key.
- For OpenRouter, use `openrouter:<provider>/<model_id>` as the value of `C2S_MODEL` and supply your OpenRouter API key.
  OpenRouter may reject requests if their estimated cost exceeds your available credits. **Please set `C2S_MAX_TOKENS`** according to the model's output limit and your available credits (e.g., `export C2S_MAX_TOKENS=32768`). If you encounter an HTTP 402 error due to insufficient credits, consider reducing this value or adding credits.

```sh
export C2S_MODEL="ds:<model_id>"
export C2S_API_KEY="<api_key>"
export C2S_LLM_OUTPUT_MODE="json"
```

- **C2S** requests JSON output from the provider in `json` mode. To specify the response format in the prompt and parse the response locally, set `C2S_LLM_OUTPUT_MODE` to `prompt`.
- **LLM-Direct** uses JSON mode and reads `C2S_MODEL` and `C2S_API_KEY` by default. To configure it separately, set `LLM_MODEL` and `LLM_API_KEY`.

Both approaches use `paraphrase-multilingual-MiniLM-L12-v2` for similarity checking. The first run downloads this model from Hugging Face unless it is already cached.

## Quick Start

For a quick end-to-end run on the taxi application, follow the steps for any one of the three approaches below.

**A single run can be time-consuming (the default time limit is one hour per synthesis attempt, as in the paper).**

### C2S

1. Generate the constraint intent and semantics (Stage 1) and synthesize a constraint template (Stage 2).

   ```sh
   uv run python -m modules.invention --scenario taxi --invent-times 1
   ```

   C2S saves the constraint template under `outputs/invention/converter/taxi/<run_dir>/`.

2. Find the directory generated in Step 1 under `outputs/invention/converter/taxi/`. Replace `<run_dir>` below with its name to instantiate the template using the taxi context sequence (Stage 3).

   ```sh
   RUN_DIR="<run_dir>"
   uv run python -m modules.instantiation --scenario taxi --run-dir "$RUN_DIR" --data 5000 --concurrent
   ```

   C2S saves the instantiation log and, on success, the instantiated constraint (`constraint.xml` and `bfuncs.py`) under `outputs/instantiation/<run_dir>/`.

3. Extract the synthesized constraints from the same run.

   ```sh
   uv run python -m modules.utils.extract_constraints \
     --scenario taxi --run-dir "$RUN_DIR" --output-dir taxi_C2S_example
   ```

   Under `constraints/taxi_C2S_example/`, `xml/` contains the logical structures, `py/` contains the predicates, and `mapping.json` links the extracted constraints to their source templates.

### LLM-Direct

Run the following command to generate and instantiate a constraint template.

```sh
uv run python -m modules.baselines.llm \
  --scenario taxi --context-sequence inputs/taxi/5000.csv \
  --num-attempts 1 --output-dir constraints/taxi_LLMDirect_example
```

Under `constraints/taxi_LLMDirect_example/generated/`, LLM-Direct saves the templates and parameter assignments in `raw/`, the converted constraints in `xml/` and `py/`, and the run summary in `analysis_report.json`.

### AR+

1. Mine a constraint from the taxi context sequence.

   ```sh
   uv run python -m modules.baselines.ar_plus \
     --data-file inputs/taxi/5000.csv --run-times 1 --output-dir constraints/taxi_AR+_example
   ```

   AR+ saves the log for each attempt and any mined constraints (in JSON format) in `constraints/taxi_AR+_example/raw/`.

2. Once `raw/` contains a JSON file, convert the mined constraints into XML and Python.

   ```sh
   uv run python -m modules.baselines.ar_plus.convert_and_analyze \
     --input-dir constraints/taxi_AR+_example
   ```

   Under `constraints/taxi_AR+_example/`, the script saves the converted constraints in `xml/` and `py/` and the run summary in `analysis_report.json`.

## C2S Variants

The [C2S example](#c2s) enables all four mechanisms by default. To disable individual mechanisms, add the following options to the commands above.

- In **Step 1**, use `--disable-similarity-check` for similarity checking (SC) and `--disable-semantic-validation` for semantic validation, including unit validation (UV).
- In **both Steps 1 and 2**, use `--disable-parameter-domain-discretization` for parameter domain discretization (PD) and `--disable-solution-quality-optimization` for predicate sensitivity enhancement (PE).

For example, to run the SC-only variant, disable UV, PD, and PE in Step 1 and disable PD and PE in Step 2.