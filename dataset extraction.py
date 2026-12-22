import pandas as pd
import pyreadstat

# Read SPSS dataset
df, metadata = pyreadstat.read_sav(
    "DATA KUANTITATIF.sav"
)

# Display dataset
print(df.head(10))

# Dataset information
print("Dataset shape:", df.shape)
print("Participants:", len(df))
print("Variables:", len(df.columns))

# Export to Excel
df.to_excel(
    "Vision_Metabolic_Dataset.xlsx",
    index=False
)

print("Excel conversion completed!")