import re


def count_specific_word(text, search_word):
    if not text or not search_word:
        return 0

    cleaned_text = re.sub(r"[^a-zA-Z0-9\s]", "", text.lower())
    cleaned_target = re.sub(r"[^a-zA-Z0-9\s]", "", search_word.lower()).strip()

    if not cleaned_target:
        return 0

    words = cleaned_text.split()
    count = 0
    for word in words:
        if word == cleaned_target:
            count += 1

    return count


def identify_most_common_word(text):
    if not text or not text.strip():
        print("Most common word:", None)
        return None

    cleaned_text = re.sub(r"[^a-zA-Z0-9\s]", "", text.lower())
    words = cleaned_text.split()

    if not words:
        print("Most common word:", None)
        return None

    word_counts = {}
    for word in words:
        if word in word_counts:
            word_counts[word] += 1
        else:
            word_counts[word] = 1

    most_common = None
    highest_count = 0
    for word, count in word_counts.items():
        if count > highest_count:
            highest_count = count
            most_common = word

    print("Most common word:", most_common)
    return most_common


def calculate_average_word_length(text):
    if not text or not text.strip():
        return 0.0

    cleaned_text = re.sub(r"[^a-zA-Z0-9\s]", "", text)
    words = cleaned_text.split()

    if len(words) == 0:
        return 0.0
    else:
        total_characters = 0
        index = 0
        while index < len(words):
            total_characters += len(words[index])
            index += 1
        return float(total_characters / len(words))


def count_paragraphs(text):
    if not text or not text.strip():
        return 1
    else:
        paragraphs = [
            p for p in re.split(r"\r?\n\s*\r?\n", text.strip()) if p.strip()
        ]
        return len(paragraphs) if paragraphs else 1


def count_sentences(text):
    if not text or not text.strip():
        return 1
    else:
        raw_sentences = re.split(r"[.!?]+", text)
        sentences = []
        for sentence in raw_sentences:
            if sentence.strip():
                sentences.append(sentence.strip())

        return len(sentences) if sentences else 1