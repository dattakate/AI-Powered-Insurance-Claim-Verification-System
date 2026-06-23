import pandas as pd

history = pd.read_csv("dataset/user_history.csv")

def get_history(user_id):
    row = history[history["user_id"] == user_id]
    return row.iloc[0].to_dict() if len(row) else {}