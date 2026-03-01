import pandas as pd
# create a dictionary to store the data
data = {
    "Name": ["Hamza", "Faizan", "Rehan"],
    "Age": [24, 35, 12],
    "Country": ["Pakistan", "UK", "Canada"]
}

# create a DataFrame from the dictionary
df = pd.DataFrame(data)
print(df)

# save the DataFrame to a CSV file
# df.to_csv("output.csv", index=False)
# save the DataFrame to an Excel file
# df.to_excel("output.xlsx", index=False)
# save the DataFrame to a JSON file
df.to_json("output.json", index=False)