import pandas as pd
import numpy as np

# Settings
num_rows = 200
num_cols = 30

# Create column names: column_1, column_2, ..., column_30
columns = [f"column_{i+1}" for i in range(num_cols)]

# Generate random integers between 1 and 100
data = np.random.randint(1, 101, size=(num_rows, num_cols))

# Create DataFrame
df = pd.DataFrame(data, columns=columns)

# Save to CSV
df.to_csv("random_dataset.csv", index=False)

print("Dataset generated: random_dataset.csv")
