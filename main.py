from metadata_analyzer import MetadataAnalyzer
from analysis_visualization import AnalyzerVisualizer

if __name__ == "__main__":
    # Initialize and clean data
    analyzer = MetadataAnalyzer("metadata.csv")
    analyzer.load_data()
    analyzer.explore_data()
    analyzer.clean_data()
    analyzer.summary_cleaned_data()

    print("=== Done! Data is ready for analysis ===\n")

    # Initialize visualizer with cleaned data
    visualizer = AnalyzerVisualizer(analyzer.df_clean)
    visualizer.analyze_publication_year()
    visualizer.analyze_top_journals()
    visualizer.analyze_title_words()
