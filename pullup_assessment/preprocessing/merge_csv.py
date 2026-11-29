import os
import pandas as pd

# Input directory containing CSV files
input_csv_directory = "D:\Education\9th Semester\Senior Project I\Codes\Testing Hsipu2"

# Output CSV file
output_csv_file = "ytz_combined.csv"

# List all CSV files in the input directory
csv_files = [f for f in os.listdir(input_csv_directory) if f.endswith('.csv')]
#csv_files = ['nonstandard_ytz_output_combined.csv','standard_ytz_output_combined.csv']

# Create an empty list to store DataFrames
dfs = []

# Loop through each CSV file and read it into a DataFrame
for csv_file in csv_files:
    file_path = os.path.join(input_csv_directory, csv_file)

    # Read the CSV file into a DataFrame
    df = pd.read_csv(file_path)

    # Append the DataFrame to the list
    dfs.append(df)

# Concatenate all DataFrames in the list along the rows (axis=0)
combined_data = pd.concat(dfs, ignore_index=True)

# Write the combined data to a new CSV file
combined_data.to_csv(output_csv_file, index=False)

print(f"Combined data written to {output_csv_file}")
