import seaborn as sns
import matplotlib.pyplot as plt

# Load built-in dataset
df = sns.load_dataset("tips")


# BASIC BARPLOT

sns.barplot(x="day", y="total_bill", data=df)

plt.title("Average Total Bill by Day")
plt.xlabel("Day of Week")
plt.ylabel("Average Total Bill")

plt.show()



# ADVANCED BARPLOT CUSTOMIZATION


# Set style for better visuals
sns.set_style("whitegrid")

# Barplot with hue (categorical grouping)
plt.figure(figsize=(8, 5))
sns.barplot(
    x="day",
    y="total_bill",
    hue="sex",          # Compare Male vs Female
    data=df,
    palette="coolwarm"  # Color theme
)

plt.title("Average Total Bill by Day and Gender")
plt.xlabel("Day")
plt.ylabel("Average Bill")
plt.legend(title="Gender")

plt.show()



# ERROR BARS & ESTIMATION


# Seaborn barplot shows mean by default
# and includes confidence intervals (error bars)

plt.figure(figsize=(8, 5))
sns.barplot(
    x="day",
    y="total_bill",
    data=df,
    ci=95,              # Confidence interval (default)
    estimator=sum       # Use sum instead of mean
)

plt.title("Total Revenue by Day (Sum of Bills)")
plt.show()



# SORTING VALUES


# Sort days by average total bill
order = df.groupby("day")["total_bill"].mean().sort_values().index

plt.figure(figsize=(8, 5))
sns.barplot(
    x="day",
    y="total_bill",
    data=df,
    order=order
)

plt.title("Sorted Average Total Bill by Day")
plt.show()



# ROTATING LABELS (useful for long text)


plt.figure(figsize=(8, 5))
sns.barplot(x="day", y="total_bill", data=df)

plt.xticks(rotation=45)
plt.title("Rotated Labels Example")

plt.show()