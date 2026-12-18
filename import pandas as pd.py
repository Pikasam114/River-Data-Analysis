import pandas as pd

df = pd.read_csv("waterquality.csv", sep=";")

# 1. Check shape, missing values, and exact category counts
print("Shape:", df.shape)
print("Missing values:\n", df.isna().sum())
print("\nSections:\n", df["river_section"].value_counts())
print("\nSeasons:\n", df["saison"].value_counts())

# 2. Helper function for location & dispersion
def summarize_group(data, group_col):
    cols = ["nitrate_mgL", "oxygen_mgL"]
    summary = data.groupby(group_col)[cols].agg([
        "count", "mean", "std", "median", "min", "max",
        lambda s: s.quantile(0.75) - s.quantile(0.25)
    ])
    summary.rename(columns={"<lambda_0>": "IQR"}, inplace=True)
    return summary

# 3. Summary by season (for spring vs. autumn) and by river section
print("\n--- By Season ---")
print(summarize_group(df, "saison"))

print("\n--- By River Section ---")
print(summarize_group(df, "river_section"))