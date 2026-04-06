import pandas as pd
data = pd.read_csv("training_data.csv")
print(data["attack_type"].value_counts())
