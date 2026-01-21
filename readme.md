# V-CAGE Dataset Generation

This project uses `code_gen/generate_dataset.py` to automate the creation of high-quality, verified robotic manipulation datasets. The pipeline combines Large Language Models (LLMs) for natural language instruction generation with a physics-based simulation for execution and verification.

## Overview

The `generate_dataset.py` script orchestrates the following process:
1.  **Task Chain Loading**: Reads sequences of robotic tasks (chains) from a configuration file.
2.  **Instruction Generation**: Uses an LLM agent to generate diverse natural language instructions for each task chain.
3.  **Simulation & Verification**: Executes the task chains in the V-CAGE simulation environment.
    *   **Ground Truth Verification**: Checks physical states (e.g., object positions) to ensure sub-task success.
    *   **VLM Verification (Optional)**: Uses Vision-Language Models to visually verify task completion.
4.  **Data Collection**: Saves successful episodes (trajectories, images, and instructions) for training Visual-Language-Action (VLA) models.

## Usage

Run the script from the project root:

```bash
python code_gen/generate_dataset.py [OPTIONS]
```

### Key Arguments

| Argument | Default | Description |
| :--- | :--- | :--- |
| `--chain-file` | `data/ablation_chain.json` | Path to the JSON file defining the task chains. |
| `--episodes` | `1` | Number of **successful** episodes to collect per task chain. |
| `--num-prompts` | `5` | Number of natural language instruction variations to generate per episode. |
| `--vlm` | `False` | Enable VLM-based verification. If set, tasks must pass both physical checks and VLM visual checks. |
| `--filter-chain` | `None` | Run only chains containing this substring in their name (useful for debugging). |
| `--headless` | `True` | Run simulation without GUI. Use `--no-headless` to see the visualization. |
| `--output` | `data/dataset_generation_results.json` | Path to save the statistical summary of the generation run. |

### Example Commands

**Generate 50 successful episodes for all chains:**
```bash
python code_gen/generate_dataset.py --episodes 50
```

**Debug a specific chain (e.g., "place_apple") with visualization:**
```bash
python code_gen/generate_dataset.py --filter-chain place_apple --episodes 1 --no-headless
```

**Enable enhanced verification with VLM:**
```bash
python code_gen/generate_dataset.py --episodes 10 --vlm
```

## Data Structure

The generated dataset is organized in the `data/` directory:

```text
data/
├── <chain_name>/
│   └── <setting>/ (default: chain_data)
│       ├── instructions/
│       │   └── episode<id>.json  # Contains LLM-generated instructions
│       └── ... (trajectory data saved by the simulation execution)
└── dataset_generation_results.json  # Summary statistics of the run
```

## Workflow Details

### 1. Task Chains
Input chains are defined in JSON format (e.g., `ablation_chain.json`). Each chain consists of a list of sub-tasks (e.g., `["open_drawer", "pick_apple", "place_in_drawer"]`).

### 2. LLM Prompt Generation
The script queries an LLM (via `gpt_agent.py`) to rewrite the sequence of sub-tasks into fluid natural language commands.
*   *Input*: "open_drawer, then pick_apple, then place_in_drawer"
*   *Output*: "Open the drawer, grab the apple, and put it inside."

### 3. Execution & Validation
The `ChainExecutor` runs the tasks sequentially.
*   **Setup**: Initializes the scene with random variations (seeds).
*   **Execution**: Validates each sub-task using `check_success()` hooks in the environment.
*   **Retry**: If a task fails (physics limitation or planning error), the episode is discarded and retried with a new random seed.

### 4. Output
Only episodes where **all** sub-tasks succeed are saved. This ensures the dataset contains only high-quality, successful demonstrations.
