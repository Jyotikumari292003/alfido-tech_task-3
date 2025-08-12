import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

df = pd.read_csv("Instagram Dataset.csv")
print(" Dataset Loaded Successfully\n")

print(df.head())
print(df.info())
print(df.isnull().sum())

df.dropna(inplace=True)
print(" Cleaned Data. Shape:", df.shape)

plt.figure(figsize=(8,5))
sns.histplot(df['Hashtags used count'], bins=10, kde=True, color='purple')
plt.title("Distribution of Hashtag Counts")
plt.xlabel("Hashtags Used Count")
plt.ylabel("Number of Posts")
plt.tight_layout()
plt.show()

emoji_counts = df['emoji used'].value_counts()
plt.figure(figsize=(6,6))
plt.pie(emoji_counts, labels=emoji_counts.index, autopct='%1.1f%%', colors=['lightgreen', 'lightcoral'])
plt.title("Emoji Usage in Comments")
plt.tight_layout()
plt.show()

plt.figure(figsize=(10,5))
df['posted date'] = pd.to_datetime(df['posted date'], errors='coerce')
date_counts = df['posted date'].value_counts().sort_index()
sns.lineplot(x=date_counts.index, y=date_counts.values, color='blue')
plt.title("Number of Posts per Day")
plt.xlabel("Date")
plt.ylabel("Number of Posts")
plt.xticks(rotation=45)
plt.tight_layout()
plt.show()

print(" Analysis Completed.")

