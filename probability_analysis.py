import matplotlib.pyplot as plt
import scipy.stats as stats

def probability_analysis(df):
    stats.probplot(df['age'], plot=plt)
    plt.title("Probability Plot - Age")
    plt.show()
