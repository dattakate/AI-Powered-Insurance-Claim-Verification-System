import pandas as pd

rules = pd.read_csv("dataset/evidence_requirements.csv")

def get_rule(obj):
    row = rules[rules["claim_object"] == obj]
    return row.iloc[0].to_dict() if len(row) else {}