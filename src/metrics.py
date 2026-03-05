# Depends on generate_answers.py to have generated the model's answers and saved them to responses.csv
# Computes the accuracy of the model's answers by comparing them to the expected answers and saves the results to scores.csv
import pandas as pd
from utils.evaluator import evaluate_answer

df = pd.read_csv("results/responses.csv")

df["correct"] = df.apply(
    lambda r: evaluate_answer(r["expected"], r["model_answer"]),
    axis=1
)

accuracy = df["correct"].mean()

print("Accuracy By Model:")
for model_name in df["model"].unique():
    model_accuracy = df[df["model"] == model_name]["correct"].mean()
    print(f"  {model_name}: {model_accuracy}")

print("Overall Accuracy:", accuracy)

df.to_csv("results/scores.csv", index=False)