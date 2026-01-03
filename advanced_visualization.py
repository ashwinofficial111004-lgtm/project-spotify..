import seaborn as sns
import matplotlib.pyplot as plt

def advanced_plots(df):
    sns.heatmap(df.corr(numeric_only=True), annot=True)
    plt.title("Correlation Heatmap")
    plt.show()
