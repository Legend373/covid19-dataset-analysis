import matplotlib.pyplot as plt
from collections import Counter

class AnalyzerVisualizer:
    def __init__(self, df_clean):
        self.df_clean = df_clean

    def analyze_publication_year(self):
        if 'pub_year' not in self.df_clean.columns:
            print("No publication year column found.")
            return

        papers_per_year = self.df_clean['pub_year'].value_counts().sort_index()
        print("=== Papers by Publication Year ===")
        print(papers_per_year, "\n")

        plt.figure(figsize=(10,5))
        papers_per_year.plot(kind='bar', color='skyblue')
        plt.title("Number of Papers per Year")
        plt.xlabel("Year")
        plt.ylabel("Number of Papers")
        plt.xticks(rotation=45)
        plt.tight_layout()
        plt.show()

    def analyze_top_journals(self, top_n=10):
        if 'journal' not in self.df_clean.columns:
            print("No journal column found.")
            return

        top_journals = self.df_clean['journal'].value_counts().head(top_n)
        print(f"=== Top {top_n} Journals ===")
        print(top_journals, "\n")

        plt.figure(figsize=(10,5))
        top_journals.plot(kind='bar', color='salmon')
        plt.title(f"Top {top_n} Journals Publishing Research")
        plt.xlabel("Journal")
        plt.ylabel("Number of Papers")
        plt.xticks(rotation=45)
        plt.tight_layout()
        plt.show()

    def analyze_title_words(self, top_n=20):
        if 'title' not in self.df_clean.columns:
            print("No title column found.")
            return

        all_titles = " ".join(self.df_clean['title'].dropna().astype(str)).lower()
        words = all_titles.split()
        stopwords = set(["the", "of", "and", "in", "on", "for", "a", "an", "to", "with", "by", "at"])
        filtered_words = [w.strip(".,;:!?()[]") for w in words if w not in stopwords]
        word_counts = Counter(filtered_words)
        most_common_words = word_counts.most_common(top_n)

        print(f"=== Top {top_n} Most Frequent Words in Titles ===")
        for word, count in most_common_words:
            print(f"{word}: {count}")

        words_list, counts = zip(*most_common_words)
        plt.figure(figsize=(10,5))
        plt.bar(words_list, counts, color='lightgreen')
        plt.title(f"Top {top_n} Most Frequent Words in Titles")
        plt.xlabel("Words")
        plt.ylabel("Frequency")
        plt.xticks(rotation=45)
        plt.tight_layout()
        plt.show()
