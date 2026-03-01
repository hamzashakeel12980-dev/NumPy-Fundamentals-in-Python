import pandas as pd

#read the date from the csv file
# df = pd.read_csv("D:\Pandas\sales_data_sample.csv", encoding='latin-1')
# df = pd.read_excel("D:\Pandas\SampleSuperstore.xlsx" , sheet_name="Orders")
df = pd.read_json("sample_Data.json")


print(df)

# gcsfs is a Python library that provides an interface for working with Google Cloud Storage (GCS) using the filesystem abstraction. It allows you to read and write files in GCS as if they were local files on your system. This can be particularly useful when working with large datasets stored in GCS, as it enables seamless integration with various data processing libraries and tools.