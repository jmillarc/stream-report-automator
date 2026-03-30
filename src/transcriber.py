import os
import whisper

# Formatos de audio/video que acepta el programa
ALLOWED_FORMATS = [".wav", ".mp3", ".mp4"]

def get_output_path(input_path):
    """Genera la ruta del archivo .txt de salida basada en el nombre del archivo original."""
    # Extraemos solo el nombre del archivo sin la extensión
    filename = os.path.splitext(os.path.basename(input_path))[0]
    # Guardamos el resultado en la carpeta transcriptions/
    return os.path.join("transcriptions", filename + ".txt")

def transcribe_file(file_path):
    """Recibe la ruta de un archivo de audio o video y devuelve el texto transcrito."""

    # Verificamos que el archivo realmente existe en el sistema
    if not os.path.exists(file_path):
        print(f"Error: no se encontró el archivo '{file_path}'")
        return

    # Verificamos que el formato sea uno de los que soportamos
    extension = os.path.splitext(file_path)[1].lower()
    if extension not in ALLOWED_FORMATS:
        print(f"Error: formato '{extension}' no soportado. Usá .wav, .mp3 o .mp4")
        return

    print(f"\nCargando modelo de transcripción...")
    # Cargamos el modelo "small" de Whisper — buena precisión en español sin ser demasiado pesado
    # La primera vez descarga ~480MB automáticamente
    model = whisper.load_model("small")

    print(f"Transcribiendo '{os.path.basename(file_path)}'... esto puede tardar unos minutos.")
    # Transcribimos forzando español para mayor precisión
    result = model.transcribe(file_path, language="es")

    # Obtenemos el texto completo del resultado
    text = result["text"].strip()

    # Generamos la ruta del archivo de salida
    output_path = get_output_path(file_path)

    # Escribimos el texto en el archivo .txt con codificación UTF-8 (importante para tildes y ñ)
    with open(output_path, "w", encoding="utf-8") as f:
        f.write(text)

    print(f"\nTranscripción completada.")
    print(f"Archivo guardado en: {output_path}")
    print(f"\n--- Vista previa (primeros 300 caracteres) ---")
    print(text[:300])


# Punto de entrada del programa
if __name__ == "__main__":
    print("=== Transcriptor de Audio/Video a Texto ===")
    print("Formatos aceptados: .wav | .mp3 | .mp4")
    print("-------------------------------------------")

    # Le pedimos al usuario la ruta del archivo
    file_path = input("\nIngresá la ruta del archivo a transcribir: ").strip()

    # Removemos comillas por si el usuario arrastró el archivo desde Finder
    file_path = file_path.replace('"', '').replace("'", '')

    transcribe_file(file_path)
