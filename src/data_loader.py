import pandas as pd


# Columnas que el CSV DEBE tener para que el reporte funcione
REQUIRED_COLUMNS = [
    "date",
    "stream_title",
    "duration_minutes",
    "avg_viewers",
    "peak_viewers",
]


def load_csv(file_path):
    """Carga un archivo CSV y devuelve un DataFrame de pandas."""
    # Intentamos leer el archivo CSV
    try:
        df = pd.read_csv(file_path)
    except FileNotFoundError:
        raise FileNotFoundError(
            f"No se encontró el archivo: '{file_path}'. "
            "Verificá que la ruta sea correcta."
        )

    return df


def validate_data(df):
    """Valida que el DataFrame tenga las columnas obligatorias y limpia los datos."""
    # Verificamos que el DataFrame no esté vacío (0 filas = no hay datos)
    if df.empty:
        raise ValueError(
            "El archivo CSV está vacío. No tiene datos para analizar."
        )

    # Verificamos que las columnas obligatorias existan en el CSV
    missing_columns = [
        col for col in REQUIRED_COLUMNS if col not in df.columns
    ]
    if missing_columns:
        raise ValueError(
            f"Faltan columnas obligatorias en el CSV: {missing_columns}. "
            f"Las columnas requeridas son: {REQUIRED_COLUMNS}"
        )

    # Convertimos la columna 'date' de texto a formato fecha
    # Esto permite hacer cálculos con fechas después (ordenar, rangos, etc.)
    df["date"] = pd.to_datetime(df["date"])

    # Si hay filas con datos faltantes en columnas obligatorias, las eliminamos
    rows_before = len(df)
    df = df.dropna(subset=REQUIRED_COLUMNS)
    rows_removed = rows_before - len(df)

    if rows_removed > 0:
        print(
            f"⚠ Se eliminaron {rows_removed} filas con datos incompletos "
            f"en columnas obligatorias."
        )

    # Verificamos que después de limpiar aún queden datos
    if df.empty:
        raise ValueError(
            "Después de eliminar filas incompletas, no quedan datos. "
            "Revisá que el CSV tenga datos válidos en las columnas obligatorias."
        )

    return df
