# LLM Eval Harness

A Python tool for evaluating large language models.

## Requirements

- **Python**: 3.11 or higher
- **Poetry**: For dependency management

## Setup Instructions

### 1. Install Python

Ensure you have Python 3.11 or higher installed on your system. You can check your Python version with:

```bash
python --version
```

Or which versions, if using mise:

```bash
mise ls python
```

### 2. Install Poetry

Poetry is used for dependency management and packaging. Install it using one of the following methods:

**Using pip:**
```bash
pip install poetry
```

**Using Homebrew (macOS):**
```bash
brew install poetry
```

**Using official installer:**
```bash
curl -sSL https://install.python-poetry.org | python3 -
```

### 3. Install Project Dependencies

Clone or navigate to the project directory, then install dependencies using Poetry:

```bash
poetry install
```

This will read the `pyproject.toml` file and install all required dependencies along with development dependencies.

### 4. Activate the Virtual Environment

Poetry automatically creates and manages a virtual environment. In Poetry 2.0.0+, you can activate it using:

```bash
poetry env activate
```

Alternatively, run commands within the environment using `poetry run`:

```bash
poetry run python <script.py>
```

### 5. Configure API Keys

Copy the example environment file and configure your API keys:

```bash
cp .env.example .env
```

Edit the `.env` file and add your Google Gemini API key:

```dotenv
GEMINI_API_KEY=your_actual_api_key_here
```

To get a Gemini API key:
1. Go to [Google AI Studio](https://aistudio.google.com/)
2. Sign in with your Google account
3. Create a new API key or use an existing one
4. Copy the key to your `.env` file

For information about available Gemini models, see the [Gemini API documentation](https://ai.google.dev/models/gemini).

### 6. Generate Evaluation Results

The evaluation process consists of two steps:

Before generating or grading any responses you must ensure the
SQLite database has been created and its tables are present.  The
`init_db.py` helper takes care of this:

```bash
poetry run python init_db.py
```

By default the file is named `eval.db` in the project root; you can
change this by setting the `EVAL_DB_PATH` environment variable before
running any of the scripts.


**Step 1: Generate Model Responses**

Run the script to generate answers to evaluation questions using the Gemini model:

```bash
poetry run python -m src.generate_answers
```

This will:
- Read questions from `data/eval_questions.csv`
- Generate responses using the configured Gemini model
- Save results to the responses table in `eval.db` with SQLite

Note: This is the performance and cost bottleneck and should only be ran when data/eval_questions is modified.

**Step 2: Judge the Models' Answers**

Run the cli to evaluate the correctness of the models' responses:

```bash
poetry run python -m src.evaluate_cli
```

This will:
- Read responses from the responses table in `eval.db`
- Prompt the user to respond to the correctness
- Save evaluations results to the evaluations table in `eval.db`

*Tip:* if you want to start fresh you can remove the database file or
run `poetry run python init_db.py` again to recreate empty tables.

Note: For purposes of going through the motions, script deletes the previous evaluations on start


**Step 3: Calculate Metrics**

Run the metrics script to evaluate the model's performance:

```bash
poetry run python -m src.metrics
```

This will:
- Read evaluations from `eval.db`
- Calculate accuracy metrics
- Print and save detailed results to `results/scores.csv`

## Development

To install development dependencies:

```bash
poetry install  # This includes dev dependencies by default
```
