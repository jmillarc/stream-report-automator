# Punto de entrada principal del Automatizador de Reportes de RRSS
# Este archivo orquesta todo el flujo: cargar datos → analizar → graficar → PDF

from src.data_loader import load_csv, validate_data
from src.data_analyzer import calculate_metrics
from src.chart_generator import generate_all_charts
from src.report_builder import generate_report


# Configuración del reporte
CHANNEL_CONFIG = {
    "channel_name": "Tech Talks Live",
    "csv_path": "data/sample_stream_data.csv",
    "output_dir": "output",
}


def main():
    print("=" * 50)
    print("Automatizador de Reportes de RRSS")
    print("=" * 50)

    # --- Fase 2: Carga y validación de datos ---
    print("\n📂 Cargando datos del CSV...")
    df = load_csv(CHANNEL_CONFIG["csv_path"])
    df = validate_data(df)
    print(f"✅ Datos cargados: {len(df)} episodios encontrados.\n")

    # --- Fase 3: Análisis de métricas ---
    print("📊 Calculando métricas...")
    metrics = calculate_metrics(df)
    print("✅ Métricas calculadas:\n")

    # Mostramos cada métrica con formato legible
    labels = {
        "total_streams": "Total de streams",
        "date_start": "Fecha inicio",
        "date_end": "Fecha fin",
        "avg_viewers": "Viewers promedio",
        "peak_viewers": "Pico máximo de viewers",
        "avg_duration_minutes": "Duración promedio (min)",
        "total_new_subscribers": "Total nuevos suscriptores",
        "avg_chat_messages": "Promedio mensajes chat",
        "total_clips_created": "Total clips creados",
        "avg_engagement_rate": "Engagement promedio (%)",
    }
    for key, value in metrics.items():
        label = labels.get(key, key)
        print(f"   {label}: {value}")

    # --- Fase 4: Generación de gráficos ---
    print("\n📈 Generando gráficos...")
    chart_paths = generate_all_charts(df, CHANNEL_CONFIG["output_dir"])
    print(f"✅ {len(chart_paths)} gráficos generados en output/charts/")

    # --- Fase 5: Generación del PDF ---
    print("\n📄 Generando reporte PDF...")
    report_path = generate_report(
        metrics=metrics,
        chart_paths=chart_paths,
        channel_name=CHANNEL_CONFIG["channel_name"],
        output_dir=CHANNEL_CONFIG["output_dir"],
    )
    print(f"✅ Reporte generado: {report_path}")
    print("\n" + "=" * 50)
    print("¡Listo! Abrí el PDF para ver el reporte completo.")
    print("=" * 50)


if __name__ == "__main__":
    main()
