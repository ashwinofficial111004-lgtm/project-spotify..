import matplotlib.pyplot as plt

def basic_plots(df):
    df['age'].hist()
    plt.title("Age Distribution")
    plt.xlabel("Age")
    plt.ylabel("Count")
    plt.show()
