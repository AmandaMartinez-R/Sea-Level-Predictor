import pandas as pd
import matplotlib.pyplot as plt
from scipy.stats import linregress

def draw_plot():
    # Importar os dados
    df = pd.read_csv("epa-sea-level.csv")

    # Criar a figura
    plt.figure(figsize=(10, 6))

    # Gráfico de dispersão
    plt.scatter(df["Year"], df["CSIRO Adjusted Sea Level"], label="Data", alpha=0.6)

    # Regressão com todos os dados
    slope_all, intercept_all, _, _, _ = linregress(
        df["Year"], df["CSIRO Adjusted Sea Level"]
    )
    years_extended = pd.Series(range(1880, 2051))
    sea_level_pred_all = intercept_all + slope_all * years_extended
    plt.plot(years_extended, sea_level_pred_all, 'r', label="Fit: 1880-2050")

    # Regressão desde 2000
    df_recent = df[df["Year"] >= 2000]
    slope_recent, intercept_recent, _, _, _ = linregress(
        df_recent["Year"], df_recent["CSIRO Adjusted Sea Level"]
    )
    years_recent = pd.Series(range(2000, 2051))
    sea_level_pred_recent = intercept_recent + slope_recent * years_recent
    plt.plot(years_recent, sea_level_pred_recent, 'green', label="Fit: 2000-2050")

    # Personalizar o gráfico
    plt.title("Rise in Sea Level")
    plt.xlabel("Year")
    plt.ylabel("Sea Level (inches)")
    plt.legend()

    # Salvar imagem
    plt.savefig("sea_level_plot.png")
    return plt.gca()

