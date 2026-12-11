import re


def count_specific_word(text: str, search_word: str) -> int:
    if not text or not search_word:
        print(f"Occurrences of '{search_word}': 0")
        return 0

    target = search_word.strip().lower()
    words = re.findall(r"[a-zA-Z0-9]+", text.lower())

    count = 0 
    for word in words:
        if word == target:
            count += 1

    print(f"Occurrences of '{search_word}': {count}")
    return count


def identify_most_common_word(text: str) -> str | None:
    if not text or not text.strip():
        print("Most common word: None")
        return None

    words = re.findall(r"[a-zA-Z0-9]+", text.lower())
    if not words:
        print("Most common word: None")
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

    print(f"Most common word: '{most_common}' ({highest_count} times)")
    return most_common


def calculate_average_word_length(text: str) -> float:
    if not text or not text.strip():
        print("Average word length: 0.0")
        return 0.0

    words = re.findall(r"[a-zA-Z0-9]+", text)

    if len(words) == 0:
        average_length = 0.0
    else:
        total_characters = 0
        index = 0
        while index < len(words):
            total_characters += len(words[index])
            index += 1
        average_length = float(total_characters) / len(words)

    print(f"Average word length: {average_length:.2f}")
    return average_length


def count_paragraphs(text: str) -> int:
    if not text or not text.strip():
        print("Paragraph count: 1")
        return 1
    else:
        paragraphs = [
            p.strip() for p in re.split(r"\r?\n\s*\r?\n", text.strip()) if p.strip()
        ]
        paragraph_count = len(paragraphs) if paragraphs else 1
        print(f"Paragraph count: {paragraph_count}")
        return paragraph_count


def count_sentences(text: str) -> int:
    if not text or not text.strip():
        print("Sentence count: 1")
        return 1
    else:
        raw_sentences = re.split(r"[.!?]+", text)
        sentences = []
        for sentence in raw_sentences:
            if sentence.strip():
                sentences.append(sentence.strip())

        sentence_count = len(sentences) if sentences else 1
        print(f"Sentence count: {sentence_count}")
        return sentence_count


if __name__ == "__main__":
    sample_article = (
        "Natural Language Processing is transforming how newsrooms analyze global events. "
        "By automating text analysis, teams can uncover emerging trends in seconds!\n\n"
        "How does this technology work in practice? Algorithms parse articles into words, "
        "sentences, and paragraphs to measure patterns and extract actionable insights."
    )

    print("News Article Text Analysis")
    count_specific_word(sample_article, "newsrooms")
    identify_most_common_word(sample_article)
    calculate_average_word_length(sample_article)
    count_paragraphs(sample_article)
    count_sentences(sample_article)