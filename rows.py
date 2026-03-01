#head() tail()
# These methods return the first n rows and the last n rows of a DataFrame, respectively.
# By default, they return 5 rows, but you can specify the number of rows to return by passing an integer as an argument.
# For example, df.head(3) will return the first 3 rows of the DataFrame, and df.tail(2) will return the last 2 rows of the DataFrame.
# These methods are useful for quickly inspecting the contents of a DataFrame and getting a sense of the data it contains.
# They can also be used to check for missing values or to verify that the data has been loaded correctly.

import pandas as pd
df = pd.read_json("sample_Data.json")
print("Dispalying the first 10 rows of the DataFrame:")
print(df.head(10))
print("\nDisplaying the last 5 rows of the DataFrame:")
print(df.tail())