# 📊 COVID-19 Metadata Analyzer

A Python-based tool to **explore, clean, analyze, and visualize** COVID-19 research metadata.  
Supports both **command-line execution** and an **interactive Streamlit dashboard**.

---

## 🚀 Features

- **Data Loading & Exploration**

  - Load metadata from `metadata.csv`
  - Inspect first rows, dataset shape, column types, and missing values

- **Data Cleaning**

  - Drop columns with excessive missing values
  - Handle missing data (fill/remove)
  - Convert dates → extract publication year
  - Add derived features (e.g., abstract word count)

- **Analysis & Visualization**

  - Papers per year
  - Top journals publishing COVID-19 research
  - Frequent words in paper titles

- **Interactive Streamlit App**
  - Browse cleaned data
  - Use filters and dropdowns
  - See visualizations interactively

---

## 🗂 Project Structure

├── metadata.csv # Dataset (not included here, add your own)
├── metadata_analyzer.py # Class for loading, cleaning, exploring data
├── analysis_visualization.py # Analysis & visualization functions
├── main.py # CLI entry point (run in console)
├── streamlit_app.py # Streamlit dashboard entry point
├── README.md # Project documentation

---

## ⚙️ Installation

1.  Clone the repo:
    ```bash
    git clone https://github.com/your-username/covid-metadata-analyzer.git
    cd covid-metadata-analyzer
    ```
2.  install dependencies

        pip install -r requirements.txt

        Example requirements.txt:
                               pandas
                               matplotlib
                               streamlit

3.  ▶️ Usage

         Option 1: Run CLI Version

          Run the classic console-based analysis + matplotlib plots:

           python main.py

4.  Option 2: Run Streamlit Dashboard

         Launch the interactive web app:

           streamlit run streamlit_app.py

📊 Example Outputs

     Papers by Year

     Top Journals

     Frequent Words in Titles

     (plots will show up when you run the scripts or Streamlit app)

📝 Notes

Ensure metadata.csv is in the project root.

You can adjust cleaning thresholds, number of top journals/words, etc. directly in the class methods.

Streamlit app is for exploration, while CLI is for reproducible batch analysis.

📌 Next Steps

Add more NLP features (topic modeling, keyword extraction)

Build search functionality in Streamlit

Export cleaned dataset

✨ Happy analyzing!
