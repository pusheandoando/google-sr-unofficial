# tests/test_languages_recognition.py
from pathlib import Path

from google_sr import recognize_audio_file





AUDIOS_DIR = Path(__file__).parent / "audios"

LANGUAGE_CODES = {
    "english": "en-US",
    "french": "fr-FR",
    "german": "de-DE",
    "italian": "it-IT",
    "russian": "ru-RU",
    "spanish": "es-ES",
}





def main():
    for audio_path in sorted(AUDIOS_DIR.glob("*.wav")):
        language_name = audio_path.stem.split("_")[0]
        language_code = LANGUAGE_CODES.get(language_name)

        if language_code is None:
            print(f"{audio_path.name}: skipped, no language mapping for '{language_name}'")
            continue

        transcript = recognize_audio_file(filepath=str(audio_path), language=language_code)
        print(f"{audio_path.name} ({language_code}): {transcript}")





if __name__ == "__main__":
    main()