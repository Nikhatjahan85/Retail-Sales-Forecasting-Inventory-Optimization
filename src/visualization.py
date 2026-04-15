import matplotlib.pyplot as plt

def plot_sales(df):
    plt.plot(df["Date"], df["Sales"])
    plt.title("Sales Trend")
    plt.show()