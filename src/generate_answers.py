# Run when adding new questions to eval_questions.csv or when changing the models to generate new answers.
# Uses AI Model to generate answers to questions in the eval_questions.csv file and saves the results to responses.csv
import os
import pandas as pd
from tqdm import tqdm
import google.genai as genai
from dotenv import load_dotenv
from src import db

conn = db.get_conn()
cur = conn.cursor()

load_dotenv()

client = genai.Client(api_key=os.getenv("GEMINI_API_KEY"))
models = os.getenv("AI_MODELS").split(",")

df = pd.read_csv("data/eval_questions.csv")

for model_name in models:

    for _, row in tqdm(df.iterrows(), total=len(df)):

        response = client.models.generate_content(
            model=model_name,
            contents=row["question"]
        )

        cur.execute("""
        INSERT INTO responses
        (question, expected_answer, model_name, model_answer)
        VALUES (?, ?, ?, ?)
        """, (row['question'], row['expected_answer'], model_name, response.text))

conn.commit()
conn.close()