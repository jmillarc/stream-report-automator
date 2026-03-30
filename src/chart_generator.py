import os

import matplotlib.pyplot as plt
import numpy as np


def generate_all_charts(df, output_dir):
    """Genera todos los gráficos y devuelve una lista con las rutas de los PNGs."""
    # Creamos la carpeta de gráficos si no existe
    charts_dir = os.path.join(output_dir, "charts")
    os.makedirs(charts_dir, exist_ok=True)

    # Generamos cada gráfico y guardamos las rutas
    chart_paths = [
        create_viewers_over_time(df, charts_dir),
        create_peak_vs_avg_chart(df, charts_dir),
        create_engagement_chart(df, charts_dir),
        create_duration_chart(df, charts_dir),
    ]

    return chart_paths


def create_viewers_over_time(df, charts_dir):
    """Gráfico de línea: tendencia de viewers promedio a lo largo del tiempo."""
    # fig = el lienzo, ax = el gráfico dentro del lienzo
    fig, ax = plt.subplots(figsize=(10, 5))

    # Graficamos la línea con puntos marcados (marker='o')
    ax.plot(
        df["date"], df["avg_viewers"],
        marker="o", color="#2196F3", linewidth=2, markersize=6,
    )

    # Títulos y etiquetas de los ejes
    ax.set_title("Average Viewers Over Time", fontsize=14, fontweight="bold")
    ax.set_xlabel("Date")
    ax.set_ylabel("Average Viewers")
    ax.grid(True, alpha=0.3)

    # Rotamos las fechas del eje X para que no se superpongan
    plt.xticks(rotation=45)
    # tight_layout ajusta los márgenes para que no se corte nada
    plt.tight_layout()

    # Guardamos el gráfico como imagen PNG
    file_path = os.path.join(charts_dir, "viewers_over_time.png")
    fig.savefig(file_path, dpi=150)
    plt.close(fig)  # Cerramos la figura para liberar memoria

    return file_path


def create_peak_vs_avg_chart(df, charts_dir):
    """Gráfico de barras agrupadas: viewers pico vs promedio por episodio."""
    fig, ax = plt.subplots(figsize=(10, 5))

    # Creamos etiquetas cortas para cada episodio (solo "Ep 1", "Ep 2", etc.)
    episodes = [f"Ep {i+1}" for i in range(len(df))]

    # Posiciones de las barras en el eje X
    # np.arange(n) genera [0, 1, 2, ..., n-1]
    x = np.arange(len(episodes))
    bar_width = 0.35  # Ancho de cada barra

    # Dibujamos dos grupos de barras lado a lado
    # x - bar_width/2 = barras de promedio a la izquierda
    # x + bar_width/2 = barras de pico a la derecha
    ax.bar(x - bar_width / 2, df["avg_viewers"], bar_width,
           label="Avg Viewers", color="#2196F3")
    ax.bar(x + bar_width / 2, df["peak_viewers"], bar_width,
           label="Peak Viewers", color="#FF9800")

    ax.set_title("Peak vs Average Viewers", fontsize=14, fontweight="bold")
    ax.set_xlabel("Episode")
    ax.set_ylabel("Viewers")
    ax.set_xticks(x)
    ax.set_xticklabels(episodes)
    ax.legend()
    ax.grid(True, alpha=0.3, axis="y")
    plt.tight_layout()

    file_path = os.path.join(charts_dir, "peak_vs_avg.png")
    fig.savefig(file_path, dpi=150)
    plt.close(fig)

    return file_path


def create_engagement_chart(df, charts_dir):
    """Gráfico de barras: tasa de engagement por episodio."""
    fig, ax = plt.subplots(figsize=(10, 5))

    episodes = [f"Ep {i+1}" for i in range(len(df))]

    # Usamos colores que varían según el valor del engagement
    # Más engagement = color más intenso
    colors = plt.cm.YlOrRd(df["engagement_rate"] / df["engagement_rate"].max())

    ax.bar(episodes, df["engagement_rate"], color=colors)

    ax.set_title("Engagement Rate per Episode", fontsize=14, fontweight="bold")
    ax.set_xlabel("Episode")
    ax.set_ylabel("Engagement Rate (%)")
    ax.grid(True, alpha=0.3, axis="y")
    plt.tight_layout()

    file_path = os.path.join(charts_dir, "engagement.png")
    fig.savefig(file_path, dpi=150)
    plt.close(fig)

    return file_path


def create_duration_chart(df, charts_dir):
    """Gráfico de barras horizontales: duración de cada stream."""
    fig, ax = plt.subplots(figsize=(10, 5))

    # Etiquetas cortas para cada episodio
    episodes = [f"Ep {i+1}" for i in range(len(df))]

    # barh = barras horizontales (h = horizontal)
    ax.barh(episodes, df["duration_minutes"], color="#4CAF50")

    ax.set_title("Stream Duration per Episode", fontsize=14, fontweight="bold")
    ax.set_xlabel("Duration (minutes)")
    ax.set_ylabel("Episode")
    ax.grid(True, alpha=0.3, axis="x")

    # Invertimos el eje Y para que Ep 1 quede arriba
    ax.invert_yaxis()
    plt.tight_layout()

    file_path = os.path.join(charts_dir, "duration.png")
    fig.savefig(file_path, dpi=150)
    plt.close(fig)

    return file_path
