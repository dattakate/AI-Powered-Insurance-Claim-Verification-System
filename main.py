import pandas as pd
from agent import process_claim
from utils import save_output

claims = pd.read_csv("dataset/claims.csv")

results = []

for _, claim in claims.iterrows():
    try:
        results.append(process_claim(claim))
    except Exception as e:
        print(f"Error: {claim['user_id']} -> {e}")

save_output(results)

print("Finished")