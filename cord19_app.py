
# cord19_app.py
"""
CORD-19 Data Explorer
Description:
    A Streamlit app to explore COVID-19 research metadata.
    Features include:
    - Publications by year
    - Top journals
    - Word frequency in titles + Word Cloud
    - Distribution by source
    - Interactive filtering by year
"""

import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
import streamlit as st
from collections import Counter
import re
from wordcloud import WordCloud

# Loading the dataset
@st.cache_data
def load_data():
    try:
        df = pd.read_csv("metadata_sample.csv")
        return df
    except FileNotFoundError:
        st.error("⚠ metadata_sample.csv not found in this folder.")
        return pd.DataFrame()

df = load_data()

st.title("📊 CORD-19 Data Explorer")
st.write("Simple exploration of COVID-19 research papers (metadata_sample.csv)")

if df.empty:
    st.stop()

# Data Cleaning
df["publish_time"] = pd.to_datetime(df["publish_time"], errors="coerce")
df["year"] = df["publish_time"].dt.year
df = df.dropna(subset=["title"])
df["abstract_word_count"] = df["abstract"].fillna("").apply(lambda x: len(x.split()))

# Publications by year
st.header("📅 Publications by Year")
year_counts = df["year"].value_counts().sort_index()
fig, ax = plt.subplots()
sns.barplot(x=year_counts.index, y=year_counts.values, ax=ax, color="skyblue")
ax.set_title("Number of Publications by Year")
st.pyplot(fig)

# Top journals
st.header("🏛 Top Journals")
top_journals = df["journal"].value_counts().head(10)
fig, ax = plt.subplots()
sns.barplot(y=top_journals.index, x=top_journals.values, ax=ax, palette="viridis")
ax.set_title("Top 10 Journals")
st.pyplot(fig)

# Word frequency in titles
st.header("🔠 Frequent Words in Titles")
titles_text = " ".join(df["title"].dropna()).lower()
words = re.findall(r"\b[a-z]{3,}\b", titles_text)
common_words = Counter(words).most_common(20)
st.write(pd.DataFrame(common_words, columns=["Word", "Frequency"]))

# Word cloud
st.subheader("☁️ Word Cloud of Titles")
wc = WordCloud(width=800, height=400, background_color="white").generate(" ".join(words))
fig, ax = plt.subplots(figsize=(8, 4))
ax.imshow(wc, interpolation="bilinear")
ax.axis("off")
st.pyplot(fig)

# Distribution by source
st.header("📚 Distribution by Source")
if "source_x" in df.columns:
    source_counts = df["source_x"].value_counts().head(10)
    fig, ax = plt.subplots()
    sns.barplot(y=source_counts.index, x=source_counts.values, ax=ax, palette="magma")
    ax.set_title("Top 10 Sources")
    st.pyplot(fig)
else:
    st.info("No 'source_x' column found in this dataset sample.")

# Interactive filtering
st.header("🔍 Explore by Year Range")
min_year = int(df["year"].min()) if df["year"].notnull().any() else 2019
max_year = int(df["year"].max()) if df["year"].notnull().any() else 2022
year_range = st.slider("Select year range", min_year, max_year, (2020, 2021))
filtered = df[(df["year"] >= year_range[0]) & (df["year"] <= year_range[1])]
st.write(f"Showing {len(filtered)} papers between {year_range[0]} and {year_range[1]}")
st.dataframe(filtered[["title", "authors", "journal", "year"]].head(20))

# Reflection
st.header("📌 Notes")
st.write("""
- The dataset contains COVID-19 related papers.
- Analysis shows a large spike in publications in 2020–2021.
- Journals like medRxiv and bioRxiv were major sources.
- Title word frequency highlights common research themes.
- This app provides basic filtering and visualization for exploration.
""")
