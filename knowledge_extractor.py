import re
from collections import Counter


def clean_text(text):
   
    text = re.sub(r"\s+", " ", text)
    return text.strip()


def split_sentences(text):
   
    text = clean_text(text)

    sentences = re.split(r'(?<=[.!?])\s+', text)

    return [s.strip() for s in sentences if len(s.strip()) > 10]


def extract_key_points(text, max_points=8):

    sentences = split_sentences(text)

    if len(sentences) <= max_points:
        return sentences

    return sentences[:max_points]


def extract_definitions(text):
   
    keywords = [
        "is",
        "are",
        "means",
        "defined as",
        "refers to",
        "called"
    ]

    definitions = []

    for sentence in split_sentences(text):

        lower = sentence.lower()

        if any(word in lower for word in keywords):
            definitions.append(sentence)

    return definitions[:10]


def generate_flashcards(key_points):
  
    flashcards = []

    for point in key_points:

        words = point.split()

        if len(words) < 5:
            continue

        question = f"What is meant by: {' '.join(words[:5])}...?"

        flashcards.append({
            "question": question,
            "answer": point
        })

    return flashcards


def generate_mcqs(key_points):

    mcqs = []

    for point in key_points:

        words = point.split()

        if len(words) < 6:
            continue

        answer = words[0]

        options = [
            answer,
            "Option B",
            "Option C",
            "Option D"
        ]

        mcqs.append({
            "question": f"Which term best matches:\n{point}",
            "options": options,
            "answer": answer
        })

    return mcqs


def get_word_frequency(text, top_n=10):
 
    stop_words = {
        "the", "a", "an", "is", "are", "of", "to", "and",
        "for", "in", "on", "with", "that", "this", "it",
        "as", "by", "be", "or", "at", "from"
    }

    words = re.findall(r"[A-Za-z]+", text.lower())

    words = [w for w in words if w not in stop_words and len(w) > 2]

    return Counter(words).most_common(top_n)