import whisper
import os

from config import WHISPER_MODEL
from summarizer import summarize_text

model = whisper.load_model(WHISPER_MODEL)


def transcribe_audio(audio_path):

    result = model.transcribe(audio_path)

    transcript = result["text"]

    segments = []

    for segment in result["segments"]:
        segments.append({
            "speaker": "Speaker",
            "start": round(segment["start"], 2),
            "end": round(segment["end"], 2),
            "text": segment["text"].strip()
        })

    return transcript, segments


def process_audio(audio_path):
    
    print("Step 1: Starting process_audio")
    transcript, segments = transcribe_audio(audio_path)

    summary_data = summarize_text(transcript)

    return {
        "transcript": transcript,
        "segments": segments,
        "summary": summary_data["summary"],
        "key_points": summary_data["key_points"],
        "definitions": summary_data["definitions"],
        "flashcards": summary_data["flashcards"],
        "mcqs": summary_data["mcqs"],
        "word_frequency": summary_data["word_frequency"]
    }


if __name__ == "__main__":

    path = input("Enter audio path: ")

    if not os.path.exists(path):
        print("File not found.")
    else:
        result = process_audio(path)

        print("\n========== TRANSCRIPT ==========\n")
        print(result["transcript"])

        print("\n========== SUMMARY ==========\n")
        print(result["summary"])

        print("\n========== KEY POINTS ==========\n")
        for point in result["key_points"]:
            print("-", point)