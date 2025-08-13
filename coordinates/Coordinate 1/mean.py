import pandas as pd

# Load the dataset
df = pd.read_csv("random_dataset.csv")

# Calculate average for each column
column_averages = df.mean()
print("Column-wise averages:")
print(column_averages)

# Calculate total average (average of all columns)
total_average = column_averages.mean()
print("\nTotal average of all columns:", total_average)
