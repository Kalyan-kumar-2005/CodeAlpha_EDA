import pandas as pd
import matplotlib.pyplot as plt

df = pd.read_csv("netflix_titles.csv")

top10 = df.head(10)

plt.figure(figsize=(10,5))
plt.bar(range(len(top10)), range(len(top10)))

plt.title("Top 10 movies")
plt.show()