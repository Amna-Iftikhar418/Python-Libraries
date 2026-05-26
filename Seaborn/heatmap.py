import seaborn as sns
import matplotlib.pyplot as plt

# Load dataset

df = sns.load_dataset("tips")


# Select only numeric columns

numeric_df = df.select_dtypes(include=["number"])


# Compute correlation matrix

corr = numeric_df.corr()


# Create heatmap

plt.figure(figsize=(8, 6))

sns.heatmap(
    corr,
    annot=True,        # show values inside cells
    cmap="coolwarm",   # color style
    fmt=".2f",         # format numbers (2 decimal places)
    linewidths=0.5,    # space between cells
    square=True        # make cells square
)


# Titles and labels

plt.title("Correlation Heatmap (Tips Dataset)")
plt.xticks(rotation=45)
plt.yticks(rotation=0)


# Show plot

plt.savefig("heatmap.png")
plt.show()