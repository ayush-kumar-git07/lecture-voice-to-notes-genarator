import os
import uuid
from pydub import AudioSegment

# ---------------------------
# CHECK FILE VALIDITY
# ---------------------------
def allowed_file(filename):
    return '.' in filename and filename.rsplit('.', 1)[1].lower() in {
        'mp3', 'wav', 'm4a', 'flac', 'ogg', 'webm'
    }

# ---------------------------
# SAVE + CONVERT AUDIO SAFELY
# ---------------------------
def save_uploaded_file(uploaded_file):

    if uploaded_file is None:
        raise ValueError("No file uploaded")

    # Create temp folder
    os.makedirs("temp", exist_ok=True)

    # Unique input file (raw upload)
    unique_id = str(uuid.uuid4())
    input_path = os.path.join("temp", f"{unique_id}_input")

    # Save raw file
    with open(input_path, "wb") as f:
        f.write(uploaded_file.getbuffer())

    # Check file size (IMPORTANT SAFETY CHECK)
    if os.path.getsize(input_path) < 1000:
        raise ValueError("Uploaded file is empty or corrupted")

    # Output WAV path (Whisper compatible)
    output_path = os.path.join("temp", f"{unique_id}_converted.wav")

    try:
        # Load audio (FFMPEG REQUIRED)
        audio = AudioSegment.from_file(input_path)

        # Convert to Whisper-friendly format
        audio = audio.set_channels(1)        # mono
        audio = audio.set_frame_rate(16000)  # 16kHz

        audio.export(output_path, format="wav")

    except Exception as e:
        raise RuntimeError(f"Audio conversion failed: {str(e)}")

    # Final validation
    if not os.path.exists(output_path):
        raise RuntimeError("WAV conversion failed")

    if os.path.getsize(output_path) < 1000:
        raise RuntimeError("Converted audio is empty")

    return output_path