"""Summarization and notes for the lecture app. Run this file to test the model."""
from functools import lru_cache
import logging

from config import SUMMARY_MODEL
from knowledge_extractor import (
    extract_key_points,
    extract_definitions,
    generate_flashcards,
    generate_mcqs,
    get_word_frequency,
)

# Hugging Face's Safetensors conversion of sshleifer/distilbart-cnn-12-6.
_REVISION = "95feb08f24155b9d2c13fef5e7cd0338cfde8db3"


@lru_cache(maxsize=1)
def _load_pipeline():
    from transformers import pipeline

    return pipeline(
        "summarization",
        model=SUMMARY_MODEL,
        revision=_REVISION,
        model_kwargs={"use_safetensors": True},
    )


def _model_summary(text):
    # Keep the model in a local variable. A failed load cannot leave it undefined.
    model = _load_pipeline()
    result = model(
        text,
        max_length=180,
        min_length=min(60, max(5, len(text.split()) // 4)),
        truncation=True,
        do_sample=False,
    )
    summary = result[0]["summary_text"].strip()
    if not summary:
        raise ValueError("The summarization model returned an empty result.")
    return summary


def summarize_text(text):
    text = (text or "").strip()
    key_points = extract_key_points(text)
    summary = ""
    if text:
        try:
            # Preserve the original app's 1024-character input limit for DistilBART.
            summary = _model_summary(text[:1024])
        except Exception:
            logging.exception("AI summary failed. Keeping the transcript and notes.")
            excerpt = " ".join(key_points[:3]) or text[:500]
            summary = "Transcript excerpt (AI summary unavailable): " + excerpt
    return {
        "summary": summary,
        "key_points": key_points,
        "definitions": extract_definitions(text),
        "flashcards": generate_flashcards(key_points),
        "mcqs": generate_mcqs(key_points),
        "word_frequency": get_word_frequency(text),
    }


if __name__ == "__main__":
    # Test directly so any download or inference error is visible in the terminal.
    print("Testing DistilBART. The first run may download the model.")
    sample = (
        "Bubble sort compares adjacent elements and swaps them if they are in "
        "the wrong order. Each pass moves the largest remaining element to its "
        "final position. The algorithm stops when a pass makes no swaps. "
        "Although easy to implement, it is usually slow on large arrays."
    )
    print("Summary test passed:", _model_summary(sample))
