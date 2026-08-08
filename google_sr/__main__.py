# google_sr/__main__.py
import sys
import argparse

from google_sr.recognizers.audio_file import recognize_audio_file





def main():
    parser = argparse.ArgumentParser(prog="google_sr")
    parser.add_argument("-af", "--audio_file", required=True, help="Path to the audio file to transcribe.")
    parser.add_argument("-l", "--language", default="", help="Language code of the audio (e.g. en-US). Omit for auto-detection.")
    args = parser.parse_args()

    kwargs = {"filepath": args.audio_file}
    if args.language:
        kwargs["language"] = args.language

    transcript = recognize_audio_file(**kwargs)
    print(transcript)





if __name__ == "__main__":
    main()