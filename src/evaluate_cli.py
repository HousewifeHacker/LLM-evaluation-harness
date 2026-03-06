# CLI tool to manually evaluate the model's answers by comparing them to the expected answers and saving the results to a SQLite database
# Depends on init_db.py to have created the database and tables and on generate_answers.py to have generated the model's answers and saved them to the responses table
from src import db

conn = db.get_conn()
cur = conn.cursor()

next_remaining_query = """
SELECT *
FROM responses
WHERE id NOT IN (
    SELECT response_id FROM evaluations
)
LIMIT 1
"""

# Check if user wants to start fresh (delete previous evaluations)
start_fresh = input("Start fresh? (Delete all previous evaluations) [y/N]: ").lower().strip()
if start_fresh == 'y':
    cur.execute("DELETE FROM evaluations")
    conn.commit()
    print("Previous evaluations deleted.")

while True:
    row = cur.execute(next_remaining_query).fetchone()

    if not row:
        print("No more responses available for grading.")
        break

    try:
        (response_id, question, expected, model, answer) = row
    except ValueError:
        print("Error unpacking row:", row)
        continue

    print("\n----------------------")
    print("Question:", question)
    print("\nExpected:", expected)
    print("\nModel:", model)
    print("\nAnswer:", answer)
    print("----------------------")

    score = input("Score (1=correct, 0=incorrect, q=quit): ")

    if score == "q":
        break

    if score not in ("0", "1"):
        print("Invalid input. Please enter 1, 0, or q")
        continue

    cur.execute("""
        INSERT INTO evaluations (response_id, score)
        VALUES (?, ?)
    """, (response_id, score))

    conn.commit()

    print("Saved.")