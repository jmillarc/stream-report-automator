import os
from datetime import datetime

from fpdf import FPDF


def generate_report(metrics, chart_paths, channel_name, output_dir):
    """Genera el reporte PDF completo con métricas y gráficos."""
    os.makedirs(output_dir, exist_ok=True)

    pdf = FPDF()
    pdf.set_auto_page_break(auto=True, margin=15)

    # --- Página 1: Header + Tabla de métricas ---
    pdf.add_page()
    add_header(pdf, channel_name, metrics["date_start"], metrics["date_end"])
    add_metrics_table(pdf, metrics)

    # --- Página 2+: Gráficos ---
    add_charts_section(pdf, chart_paths)

    # Guardamos el PDF con nombre que incluye la fecha de generación
    today = datetime.now().strftime("%Y-%m-%d")
    file_name = f"report_{today}.pdf"
    output_path = os.path.join(output_dir, file_name)
    pdf.output(output_path)

    return output_path


def add_header(pdf, channel_name, date_start, date_end):
    """Agrega el encabezado del reporte con nombre del canal y rango de fechas."""
    # Título principal del reporte
    pdf.set_font("Helvetica", "B", 22)
    pdf.cell(w=0, h=15, text="Stream Performance Report", new_x="LMARGIN", new_y="NEXT", align="C")

    # Nombre del canal
    pdf.set_font("Helvetica", "", 16)
    pdf.set_text_color(80, 80, 80)
    pdf.cell(w=0, h=10, text=channel_name, new_x="LMARGIN", new_y="NEXT", align="C")

    # Rango de fechas
    pdf.set_font("Helvetica", "", 11)
    pdf.set_text_color(120, 120, 120)
    pdf.cell(
        w=0, h=8,
        text=f"Period: {date_start} to {date_end}",
        new_x="LMARGIN", new_y="NEXT", align="C",
    )

    # Línea separadora
    pdf.set_draw_color(200, 200, 200)
    pdf.line(10, pdf.get_y() + 5, 200, pdf.get_y() + 5)
    pdf.ln(12)

    # Volvemos al color negro para el resto del documento
    pdf.set_text_color(0, 0, 0)


def add_metrics_table(pdf, metrics):
    """Agrega la tabla resumen con todas las métricas calculadas."""
    # Título de la sección
    pdf.set_font("Helvetica", "B", 14)
    pdf.cell(w=0, h=10, text="Key Metrics", new_x="LMARGIN", new_y="NEXT")
    pdf.ln(3)

    # Definimos qué métricas mostrar y con qué etiqueta
    # Cada tupla es: (clave del diccionario, etiqueta para el PDF, formato)
    rows = [
        ("total_streams", "Total Streams", "{}"),
        ("date_start", "Start Date", "{}"),
        ("date_end", "End Date", "{}"),
        ("avg_viewers", "Average Viewers", "{:,}"),
        ("peak_viewers", "Peak Viewers", "{:,}"),
        ("avg_duration_minutes", "Avg Duration (min)", "{}"),
        ("total_new_subscribers", "New Subscribers", "{:,}"),
        ("avg_chat_messages", "Avg Chat Messages", "{:,}"),
        ("total_clips_created", "Clips Created", "{:,}"),
        ("avg_engagement_rate", "Avg Engagement Rate", "{}%"),
    ]

    # Anchos de las columnas (en mm)
    col_metric = 95
    col_value = 85

    # Encabezado de la tabla (fondo azul oscuro, texto blanco)
    pdf.set_font("Helvetica", "B", 11)
    pdf.set_fill_color(33, 150, 243)
    pdf.set_text_color(255, 255, 255)
    pdf.cell(col_metric, 9, " Metric", fill=True)
    pdf.cell(col_value, 9, " Value", fill=True, new_x="LMARGIN", new_y="NEXT")

    # Filas de datos con colores alternados (gris claro / blanco)
    pdf.set_font("Helvetica", "", 10)
    pdf.set_text_color(0, 0, 0)

    for i, (key, label, fmt) in enumerate(rows):
        if key not in metrics:
            continue

        # Filas pares = gris claro, impares = blanco
        if i % 2 == 0:
            pdf.set_fill_color(240, 240, 240)
        else:
            pdf.set_fill_color(255, 255, 255)

        value = fmt.format(metrics[key])
        pdf.cell(col_metric, 8, f" {label}", fill=True)
        pdf.cell(col_value, 8, f" {value}", fill=True, new_x="LMARGIN", new_y="NEXT")

    pdf.ln(5)


def add_charts_section(pdf, chart_paths):
    """Agrega cada gráfico como imagen en una página nueva con título descriptivo."""
    # Títulos descriptivos para cada gráfico
    chart_titles = [
        "Audience Trend - Average Viewers Over Time",
        "Retention Analysis - Peak vs Average Viewers",
        "Community Activity - Engagement Rate per Episode",
        "Content Length - Stream Duration per Episode",
    ]

    for i, chart_path in enumerate(chart_paths):
        pdf.add_page()

        # Título del gráfico
        title = chart_titles[i] if i < len(chart_titles) else f"Chart {i + 1}"
        pdf.set_font("Helvetica", "B", 13)
        pdf.cell(w=0, h=10, text=title, new_x="LMARGIN", new_y="NEXT", align="C")
        pdf.ln(5)

        # Insertamos la imagen centrada, con ancho de 180mm (casi todo el ancho de la página)
        pdf.image(chart_path, x=15, w=180)
