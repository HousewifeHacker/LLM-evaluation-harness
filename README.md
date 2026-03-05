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

## Development

To install development dependencies:

```bash
poetry install  # This includes dev dependencies by default
```

To run tests:

```bash
poetry run pytest
```
