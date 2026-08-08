# tests/transcribe_audio_file.py
import argparse

from google_sr import recognize_audio_file





def main():
    parser = argparse.ArgumentParser(prog="transcribe_audio_file")
    parser.add_argument("-af", "--audio_file", required=True, help="Path to the audio file to transcribe.")
    parser.add_argument("-l", "--language", required=True, help="Language code of the audio (e.g. en-US).")
    args = parser.parse_args()

    transcript = recognize_audio_file(filepath=args.audio_file, language=args.language)
    print(transcript)





if __name__ == "__main__":
    main()