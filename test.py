# import pandas as pd

# df = pd.read_csv("Metro_House_Rent_Cleaned.csv")

# print("Cities:", df["city"].unique())
# print("Areas:", df["area"].unique())
# print("Furniture:", df["furniture"].unique())
# print("Animal:", df["animal_allowance"].unique())

import pickle

model = pickle.load(open("model.pkl", "rb"))

print(model.feature_names_in_)
