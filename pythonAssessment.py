import re


def count_specific_word(text, search_word):
    if not text or not search_word:
        print("Occurrences:", 0)
        return 0

    cleaned_text = re.sub(r"[^a-zA-Z0-9\s]", "", text.lower())
    cleaned_target = re.sub(r"[^a-zA-Z0-9\s]", "", search_word.lower()).strip()

    if not cleaned_target:
        print("Occurrences:", 0)
        return 0

    words = cleaned_text.split()
    count = 0
    for word in words:
        if word == cleaned_target:
            count += 1

    print("Occurrences:", count)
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
        print("Average word length:", 0.0)
        return 0.0

    cleaned_text = re.sub(r"[^a-zA-Z0-9\s]", "", text)
    words = cleaned_text.split()

    if len(words) == 0:
        average_length = 0.0
    else:
        total_characters = 0
        index = 0
        while index < len(words):
            total_characters += len(words[index])
            index += 1
        average_length = float(total_characters / len(words))

    print("Average word length:", average_length)
    return average_length


def count_paragraphs(text):
    if not text or not text.strip():
        print("Paragraph count:", 1)
        return 1
    else:
        paragraphs = [
            p for p in re.split(r"\r?\n\s*\r?\n", text.strip()) if p.strip()
        ]
        paragraph_count = len(paragraphs) if paragraphs else 1
        print("Paragraph count:", paragraph_count)
        return paragraph_count


def count_sentences(text):
    if not text or not text.strip():
        print("Sentence count:", 1)
        return 1
    else:
        raw_sentences = re.split(r"[.!?]+", text)
        sentences = []
        for sentence in raw_sentences:
            if sentence.strip():
                sentences.append(sentence.strip())

        sentence_count = len(sentences) if sentences else 1
        print("Sentence count:", sentence_count)
        return sentence_count


if __name__ == "__main__":
    sample_article = (
        "Natural Language Processing is transforming how newsrooms analyze global events. "
        "By automating text analysis, teams can uncover emerging trends in seconds!\n\n"
        "How does this technology work in practice? Algorithms parse articles into words, "
        "sentences, and paragraphs to measure patterns and extract actionable insights."
    )

    count_specific_word(sample_article, "newsrooms")
    identify_most_common_word(sample_article)
    calculate_average_word_length(sample_article)
    count_paragraphs(sample_article)
    count_sentences(sample_article)