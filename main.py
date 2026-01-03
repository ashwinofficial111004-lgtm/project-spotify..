from import_data import load_data
from export_data import export_data
from data_cleaning import clean_data
from data_transformation import transform_data
from descriptive_statistics import descriptive_stats
from basic_visualization import basic_plots
from advanced_visualization import advanced_plots
from interactive_visualization import interactive_plot
from probability_analysis import probability_analysis
from kmeans_clustering import kmeans_model

df = load_data()
df = clean_data(df)
df = transform_data(df)
descriptive_stats(df)
basic_plots(df)
advanced_plots(df)
interactive_plot(df)
probability_analysis(df)
kmeans_model(df)
export_data(df)
