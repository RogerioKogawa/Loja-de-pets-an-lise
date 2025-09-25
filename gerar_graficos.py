import matplotlib.pyplot as plt
class Graficos:
    @staticmethod
    def plot_bar(df, x_col, y_col, title="", xlabel="", ylabel=""):
        plt.figure(figsize=(8,5))
        plt.bar(df[x_col], df[y_col])
        plt.title(title)
        plt.xlabel(xlabel if xlabel else x_col)
        plt.ylabel(ylabel if ylabel else y_col)
        plt.xticks(rotation=45)
        plt.tight_layout()
        plt.show()
        
    @staticmethod
    def plot_pie(df, labels_col, values_col, title=""):
        plt.figure(figsize=(6,6))
        plt.pie(df[values_col], labels=df[labels_col], autopct='%1.1f%%', startangle=90)
        plt.title(title)
        plt.show()
