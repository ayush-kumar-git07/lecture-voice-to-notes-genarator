import os
from dotenv import load_dotenv

load_dotenv()

BASE_DIR = os.path.dirname(os.path.abspath(__file__))

UPLOAD_FOLDER = os.path.join(BASE_DIR, "uploads")
OUTPUT_FOLDER = os.path.join(BASE_DIR, "outputs")
ASSETS_FOLDER = os.path.join(BASE_DIR, "assets")

os.makedirs(UPLOAD_FOLDER, exist_ok=True)
os.makedirs(OUTPUT_FOLDER, exist_ok=True)
os.makedirs(ASSETS_FOLDER, exist_ok=True)

WHISPER_MODEL = "base"       
SUMMARY_MODEL = "sshleifer/distilbart-cnn-12-6"


HF_TOKEN = os.getenv("HF_TOKEN")

SUPPORTED_FORMATS = [
    "mp3",
    "wav",
    "m4a",
    "aac",
    "ogg",
    "flac"
]

TRANSCRIPT_FILE = "transcript.txt"
SUMMARY_FILE = "summary.txt"
NOTES_FILE = "lecture_notes.txt"

PAGE_TITLE = "🎙️ Lecture Voice to Notes Generator"
PAGE_ICON = "🎓"
LAYOUT = "wide"