"""Script to initialize the evaluation database.

This script delegates to `src/db.py`, so other modules can reuse the
logic.  Run `poetry run python init_db.py` to create the file and
its tables.
"""

from src import db


def main():
    db.init_db()
    print(f"Initialized database at {db.DB_PATH}")


if __name__ == "__main__":
    main()

