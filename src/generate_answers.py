# Run when adding new questions to eval_questions.csv or when changing the models to generate new answers.
# Uses AI Model to generate answers to questions in the eval_questions.csv file and saves the results to responses.csv
import os
import pandas as pd
from tqdm import tqdm
import google.generativeai as genai
from dotenv import load_dotenv

load_dotenv()

genai.configure(api_key=os.getenv("GEMINI_API_KEY"))
models = os.getenv("AI_MODELS").split(",")

df = pd.read_csv("data/eval_questions.csv")

responses = []

for model_name in models:

    model = genai.GenerativeModel(model_name)

    for _, row in tqdm(df.iterrows(), total=len(df)):

        response = model.generate_content(row["question"])

        responses.append({
            "id": row["id"],
            "question": row["question"],
            "expected": row["expected_answer"],
            "model": model_name,
            "model_answer": response.text
        })

pd.DataFrame(responses).to_csv("results/responses.csv", index=False)