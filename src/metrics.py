# Depends on generate_answers.py to have generated the model's answers and saved them to responses table and on evaluate_cli.py to have saved the human evaluations
# Computes the accuracy of the model's answers by comparing them to the expected answers and saves the results to scores.csv
from src import db
import pandas as pd

conn = db.get_conn()

df = pd.read_sql_query("""
SELECT model_name, score
FROM responses
JOIN evaluations
ON responses.id = evaluations.response_id
""", conn)

print(df.groupby("model_name").mean())

print("Overall Accuracy:", df["score"].mean())

# Save results to scores.csv
df.groupby("model_name").mean().to_csv("results/scores.csv")