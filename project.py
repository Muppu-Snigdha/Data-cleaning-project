import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

df = pd.read_csv("tips.csv")

print(df.head())

print(df.isnull().sum())

df = df.drop_duplicates()

print(df.info())

# Graph 1
plt.figure(figsize=(6,4))
sns.countplot(x='sex', data=df)
plt.title("Male vs Female Count")
plt.show()

# Graph 2
plt.figure(figsize=(6,4))
sns.histplot(df['total_bill'])
plt.title("Total Bill Distribution")
plt.show()

# Graph 3
plt.figure(figsize=(6,4))
sns.boxplot(x='day', y='total_bill', data=df)
plt.title("Total Bill by Day")
plt.show()

df.to_csv("cleaned_data.csv", index=False)

print("Project Completed Successfully")