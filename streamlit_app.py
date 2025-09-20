import streamlit as st
import pandas as pd
from metadata_analyzer import MetadataAnalyzer
from analysis_visualization import AnalyzerVisualizer

# ===============================
# Streamlit App
# ===============================
st.set_page_config(page_title="COVID-19 Metadata Analyzer", layout="wide")

# Title and description
st.title("📊 COVID-19 Research Metadata Analyzer")
st.markdown("""
This app allows you to explore, clean, and visualize COVID-19 research metadata.
You can analyze publication trends, top journals, and most frequent words in titles.
""")

# Load and clean data
@st.cache_data
def load_and_clean(filepath):
    analyzer = MetadataAnalyzer(filepath)
    analyzer.load_data()
    analyzer.clean_data()
    return analyzer.df_clean

df_clean = load_and_clean("metadata.csv")

# Display raw data sample
st.subheader("Sample of Cleaned Data")
st.dataframe(df_clean.sample(10))  # show 10 random rows

# ===============================
# Sidebar Widgets for Interactive Analysis
# ===============================
st.sidebar.header("Analysis Options")

# Top journals
top_journals_n = st.sidebar.slider("Number of Top Journals", min_value=5, max_value=20, value=10)

# Top title words
top_words_n = st.sidebar.slider("Number of Top Title Words", min_value=10, max_value=50, value=20)

# ===============================
# Visualization
# ===============================
visualizer = AnalyzerVisualizer(df_clean)

st.subheader("📈 Papers by Publication Year")
visualizer.analyze_publication_year()  # shows plot in Streamlit

st.subheader(f"🏆 Top {top_journals_n} Journals Publishing Research")
visualizer.analyze_top_journals(top_n=top_journals_n)

st.subheader(f"🔤 Top {top_words_n} Most Frequent Words in Titles")
visualizer.analyze_title_words(top_n=top_words_n)
