# 4.
# <p>Finish 'fest_feedback.py' by wrapping the word counting in a function `analyse(text)` that prints total words, unique words and the top word for any text the user types with `input()`. Print 'No words found' for empty text. Test with an empty text, 'Great food, great music, great crowd!' (top word: great, 3 times) and one comment of your own. Paste the outputs as a comment at the end of the file.</p>


def analyse(text):

    clean_text = text

    clean_text = clean_text.replace(".", "")
    clean_text = clean_text.replace(",", "")
    clean_text = clean_text.replace("!", "")
    clean_text = clean_text.replace("?", "")

    words = clean_text.split()

    if len(words) == 0:
        print("No words found")
        return

    word_freq = {}

    for word in words:
        word = word.lower()

        if word in word_freq:
            word_freq[word] = word_freq[word] + 1
        else:
            word_freq[word] = 1

    total_words = len(words)
    unique_words = len(word_freq)

    stop_words = ["the", "and", "was", "a", "is", "to"]

    highest_count = 0
    top_word = ""

    for word, frequency in word_freq.items():

        if word not in stop_words:
            if frequency > highest_count:
                highest_count = frequency
                top_word = word

    print("Total Words:", total_words)
    print("Unique Words:", unique_words)

    if top_word == "":
        print("No top word found")
    else:
        print("Top word:", top_word, "-", highest_count, "times")


feedback = input("Enter your feedback: ")

analyse(feedback)


