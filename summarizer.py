from transformers import pipeline

from config import SUMMARY_MODEL
from knowledge_extractor import (
    extract_key_points,
    extract_definitions,
    generate_flashcards,
    generate_mcqs,
    get_word_frequency
)

summarizer = pipeline(
    "summarization",
    model=SUMMARY_MODEL
)


def summarize_text(text):

    if not text or len(text.strip()) == 0:
        return {
            "summary": "",
            "key_points": [],
            "definitions": [],
            "flashcards": [],
            "mcqs": [],
            "word_frequency": []
        }

    max_input = 1024

    if len(text) > max_input:
        text = text[:max_input]

    summary = summarizer(
        text,
        max_length=180,
        min_length=60,
        do_sample=False
    )[0]["summary_text"]

    key_points = extract_key_points(text)

    definitions = extract_definitions(text)

    flashcards = generate_flashcards(key_points)

    mcqs = generate_mcqs(key_points)

    word_frequency = get_word_frequency(text)

    return {
        "summary": summary,
        "key_points": key_points,
        "definitions": definitions,
        "flashcards": flashcards,
        "mcqs": mcqs,
        "word_frequency": word_frequency
    }