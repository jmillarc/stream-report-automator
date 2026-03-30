import pandas as pd


def calculate_basic_metrics(df):
    """Calcula las métricas básicas de streaming a partir del DataFrame."""
    # .mean() = promedio, .max() = máximo, .min() = mínimo, len() = cantidad de filas
    metrics = {
        "total_streams": len(df),
        "date_start": df["date"].min().strftime("%Y-%m-%d"),
        "date_end": df["date"].max().strftime("%Y-%m-%d"),
        "avg_viewers": round(df["avg_viewers"].mean()),
        "peak_viewers": int(df["peak_viewers"].max()),
        "avg_duration_minutes": round(df["duration_minutes"].mean()),
    }

    return metrics


def calculate_extended_metrics(df):
    """Calcula métricas de engagement. Devuelve diccionario vacío si faltan columnas."""
    metrics = {}

    # Cada métrica se calcula solo si la columna existe en el CSV
    # Así el reporte funciona aunque el CSV no tenga todas las columnas opcionales
    if "new_subscribers" in df.columns:
        metrics["total_new_subscribers"] = int(df["new_subscribers"].sum())

    if "chat_messages" in df.columns:
        metrics["avg_chat_messages"] = round(df["chat_messages"].mean())

    if "clips_created" in df.columns:
        metrics["total_clips_created"] = int(df["clips_created"].sum())

    if "engagement_rate" in df.columns:
        metrics["avg_engagement_rate"] = round(df["engagement_rate"].mean(), 1)

    return metrics


def calculate_metrics(df):
    """Calcula todas las métricas y las devuelve en un solo diccionario."""
    # Juntamos las métricas básicas y extendidas en un solo diccionario
    # El operador ** "desempaqueta" un diccionario dentro de otro
    basic = calculate_basic_metrics(df)
    extended = calculate_extended_metrics(df)

    return {**basic, **extended}
