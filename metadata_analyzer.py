import pandas as pd

class MetadataAnalyzer:
    def __init__(self, filepath):
        """
        Initialize the analyzer with a CSV file path.
        """
        self.filepath = filepath
        self.df = None
        self.df_clean = None

    # ===============================
    # Part 1: Load and Explore Data
    # ===============================
    def load_data(self):
        """Load CSV into pandas DataFrame."""
        self.df = pd.read_csv(self.filepath)
        print("✅ Data loaded successfully.")

    def explore_data(self):
        """Display initial exploration of the dataset."""
        print("=== First 5 Rows ===")
        print(self.df.head(), "\n")

        print("=== DataFrame Info ===")
        print(self.df.info(), "\n")

        print("=== Shape (rows, cols) ===")
        print(self.df.shape, "\n")

        print("=== Column Data Types ===")
        print(self.df.dtypes, "\n")

        important_cols = ["title", "abstract", "doi", "publish_time", "authors", "journal", "url"]
        print("=== Missing Values (Important Columns) ===")
        print(self.df[important_cols].isnull().sum(), "\n")

        print("=== Summary Statistics (Numerical Columns) ===")
        print(self.df.describe(), "\n")

    # ===============================
    # Part 2: Data Cleaning
    # ===============================
    def clean_data(self, missing_threshold=60):
        """
        Clean the dataset:
        - Drop columns with > missing_threshold% missing values
        - Fill text NaNs with empty strings
        - Fill numeric NaNs with median
        - Convert date columns and extract year
        - Add abstract word count
        """
        if self.df is None:
            raise ValueError("Data not loaded. Run load_data() first.")

        # Drop columns with too many missing values
        missing_pct = self.df.isnull().mean() * 100
        drop_cols = missing_pct[missing_pct > missing_threshold].index.tolist()
        self.df_clean = self.df.drop(columns=drop_cols)

        # Fill remaining missing values
        for col in self.df_clean.columns:
            if self.df_clean[col].isnull().any():
                if self.df_clean[col].dtype == 'O':  # object/string
                    self.df_clean[col] = self.df_clean[col].fillna('')
                elif pd.api.types.is_numeric_dtype(self.df_clean[col]):
                    self.df_clean[col] = self.df_clean[col].fillna(self.df_clean[col].median())
                else:
                    self.df_clean[col] = self.df_clean[col].fillna(pd.NaT)

        # Convert date column and extract year
        if 'publish_time' in self.df_clean.columns:
            self.df_clean['publish_time'] = pd.to_datetime(self.df_clean['publish_time'], errors='coerce')
            self.df_clean['pub_year'] = self.df_clean['publish_time'].dt.year

        # Create new column: abstract word count
        if 'abstract' in self.df_clean.columns:
            self.df_clean['abstract_word_count'] = self.df_clean['abstract'].str.split().str.len()

        print("✅ Data cleaning complete.")

    def summary_cleaned_data(self):
        """Display a preview and info of the cleaned data."""
        if self.df_clean is None:
            raise ValueError("Data not cleaned. Run clean_data() first.")

        print("=== Cleaned DataFrame Preview ===")
        print(self.df_clean.head(), "\n")

        print("=== Cleaned DataFrame Info ===")
        print(self.df_clean.info(), "\n")