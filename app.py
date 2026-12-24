import streamlit as st
import os

from config import PAGE_TITLE, PAGE_ICON, LAYOUT, OUTPUT_FOLDER
from utils import allowed_file, save_uploaded_file
from transcribe import process_audio
from exporter import export_txt, export_docx, export_pdf, generate_notes

# ---------------------------
# PAGE CONFIG
# ---------------------------
st.set_page_config(
    page_title=PAGE_TITLE,
    page_icon=PAGE_ICON,
    layout=LAYOUT
)

st.title("🎙️ AI Lecture Voice to Notes Generator")

st.markdown("""
Upload your lecture audio and let AI generate:

- 📝 Transcript  
- 📚 Summary  
- 📌 Key Points  
- 📖 Definitions  
- 🧠 Flashcards  
- ❓ MCQs  
""")

# ---------------------------
# SIDEBAR
# ---------------------------
st.sidebar.title("Settings")

uploaded_file = st.sidebar.file_uploader(
    "Upload Lecture Audio",
    type=["mp3", "wav", "m4a", "flac", "ogg"]
)

process = st.sidebar.button("Generate Notes")

# ---------------------------
# SESSION STATE INIT
# ---------------------------
if "result" not in st.session_state:
    st.session_state.result = None

# ---------------------------
# PROCESS BUTTON
# ---------------------------
if process:

    if uploaded_file is None:
        st.error("Please upload an audio file.")
        st.stop()

    if not allowed_file(uploaded_file.name):
        st.error("Unsupported file format.")
        st.stop()

    # Save file safely
    audio_path = save_uploaded_file(uploaded_file)

    # ---------------------------
    # SAFETY CHECKS (IMPORTANT)
    # ---------------------------
    if not os.path.exists(audio_path):
        st.error("Audio file was not saved correctly.")
        st.stop()

    file_size = os.path.getsize(audio_path)

    st.write(f"Debug - File size: {file_size} bytes")

    if file_size < 1000:
        st.error("Uploaded audio file is empty or corrupted. Please re-upload.")
        st.stop()

    # ---------------------------
    # PROCESS AUDIO
    # ---------------------------
    with st.spinner("Processing lecture..."):
        try:
            result = process_audio(audio_path)
        except Exception as e:
            st.error(f"Error during transcription: {str(e)}")
            st.stop()

    st.success("Processing Completed")

    st.session_state.result = result

# ---------------------------
# RESULT DISPLAY
# ---------------------------
result = st.session_state.result

if result:

    transcript = result.get("transcript", "")
    summary = result.get("summary", "")
    key_points = result.get("key_points", [])
    definitions = result.get("definitions", [])
    flashcards = result.get("flashcards", [])
    mcqs = result.get("mcqs", [])
    word_frequency = result.get("word_frequency", [])

    notes = generate_notes(result)

    tab1, tab2, tab3, tab4, tab5, tab6 = st.tabs([
        "Transcript",
        "Summary",
        "Key Points",
        "Definitions",
        "Flashcards",
        "MCQs"
    ])

    with tab1:
        st.subheader("Transcript")
        st.text_area("", transcript, height=400)

    with tab2:
        st.subheader("Summary")
        st.write(summary)

    with tab3:
        st.subheader("Key Points")
        if key_points:
            for point in key_points:
                st.markdown(f"- {point}")
        else:
            st.info("No key points generated.")

    with tab4:
        st.subheader("Definitions")
        if definitions:
            for definition in definitions:
                st.markdown(f"- {definition}")
        else:
            st.info("No definitions found.")

    with tab5:
        st.subheader("Flashcards")
        if flashcards:
            for i, card in enumerate(flashcards, start=1):
                with st.expander(f"Flashcard {i}"):
                    st.write("**Question:**")
                    st.write(card["question"])
                    st.write("**Answer:**")
                    st.write(card["answer"])
        else:
            st.info("No flashcards generated.")

    with tab6:
        st.subheader("MCQs")
        if mcqs:
            for i, mcq in enumerate(mcqs, start=1):
                st.markdown(f"### Question {i}")
                st.write(mcq["question"])

                for option in mcq["options"]:
                    st.write(f"• {option}")

                st.success(f"Correct Answer: {mcq['answer']}")
        else:
            st.info("No MCQs generated.")

        st.divider()

        st.subheader("Most Frequent Words")

        if word_frequency:
            # Render the word counts without loading Arrow's native table library.
            rows = [f"| {word} | {count} |" for word, count in word_frequency]
            st.markdown("\n".join(["| Word | Frequency |", "| :--- | ---: |", *rows]))
        else:
            st.info("No word counts available.")

    # ---------------------------
    # EXPORT FILES
    # ---------------------------
    transcript_path = os.path.join(OUTPUT_FOLDER, "transcript.txt")
    notes_path = os.path.join(OUTPUT_FOLDER, "lecture_notes.txt")
    pdf_path = os.path.join(OUTPUT_FOLDER, "lecture_notes.pdf")
    docx_path = os.path.join(OUTPUT_FOLDER, "lecture_notes.docx")

    export_txt(transcript, transcript_path)
    export_txt(notes, notes_path)
    export_pdf("Lecture Notes", notes, pdf_path)
    export_docx("Lecture Notes", notes, docx_path)

    st.divider()
    st.subheader("Download Files")

    col1, col2 = st.columns(2)

    with col1:
        with open(transcript_path, "rb") as file:
            st.download_button(
                "📄 Download Transcript",
                file,
                file_name="transcript.txt",
                mime="text/plain"
            )

        with open(docx_path, "rb") as file:
            st.download_button(
                "📝 Download DOCX",
                file,
                file_name="lecture_notes.docx",
                mime="application/vnd.openxmlformats-officedocument.wordprocessingml.document"
            )

    with col2:
        with open(pdf_path, "rb") as file:
            st.download_button(
                "📕 Download PDF",
                file,
                file_name="lecture_notes.pdf",
                mime="application/pdf"
            )

        with open(notes_path, "rb") as file:
            st.download_button(
                "📃 Download TXT Notes",
                file,
                file_name="lecture_notes.txt",
                mime="text/plain"
            )

# ---------------------------
# FOOTER
# ---------------------------
st.divider()

st.markdown(
    "<center><h5>AI Lecture Voice to Notes Generator</h5></center>",
    unsafe_allow_html=True
)
