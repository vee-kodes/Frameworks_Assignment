import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt
from wordcloud import WordCloud

st.title("CORD-19 Data Explorer")
st.write("Exploration of COVID-19 research papers (representative sample)")

# Load data with random sampling for representativeness
@st.cache_data
def load_data(sample_size=5000):
    useful_cols = ["cord_uid", "source_x", "title", "abstract", "publish_time", "authors", "journal"]
    
    # Load full CSV
    data = pd.read_csv("cord19_metadata_small.csv", usecols=useful_cols)
    
    # Convert publish_time to datetime - year
    data["publish_time"] = pd.to_datetime(data["publish_time"], errors="coerce")
    data["publish_year"] = data["publish_time"].dt.year
    
    # Take a random sample for the app
    data_sample = data.sample(n=min(sample_size, len(data)), random_state=42)
    
    return data_sample

data = load_data(sample_size=5000)

# Show sample of data
st.subheader("Sample Data")
st.dataframe(data.head())

# Year slider
min_year, max_year = int(data["publish_year"].min()), int(data["publish_year"].max())
year_range = st.slider("Select year range", min_year, max_year, (2019, 2021))
filtered_data = data[(data["publish_year"] >= year_range[0]) & (data["publish_year"] <= year_range[1])]

# Visualization: publications per year
st.subheader("Publications by Year")
pub_counts = filtered_data["publish_year"].value_counts().sort_index()
fig, ax = plt.subplots(figsize=(10,5))
pub_counts.plot(kind="bar", ax=ax)
ax.set_xlabel("Year")
ax.set_ylabel("Count")
ax.set_title("Publications by Year")
st.pyplot(fig)

# Word cloud of titles (small random sample for memory)
st.subheader("Word Cloud of Paper Titles")
if st.checkbox("Generate Word Cloud (Small Sample)"):
    sample_titles = filtered_data["title"].dropna().sample(min(500, len(filtered_data)), random_state=42)
    text = " ".join(sample_titles.astype(str))
    wordcloud = WordCloud(width=800, height=400, max_words=50, background_color="white").generate(text)
    fig, ax = plt.subplots(figsize=(10,5))
    ax.imshow(wordcloud, interpolation="bilinear")
    ax.axis("off")
    st.pyplot(fig)
