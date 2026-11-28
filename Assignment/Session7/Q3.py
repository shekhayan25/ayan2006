# 3.
# <p>Add a 'Top word' line to 'fest_feedback.py' that loops through `word_freq.items()` and prints the most frequent word and its count, ignoring the stop words in your list `['the', 'and', 'was', 'a', 'is', 'to']`. For a tie, keep the first word found. Constraint: Do not use `max()`; track the highest count with a variable.</p>



feedback = """
the college fest was amazing and the music was wonderful
the food was tasty and the decorations were beautiful
the dance performance was energetic and the crowd was happy
the games were exciting and the volunteers were helpful
the college fest was memorable and the music was fantastic
"""

clean_text = feedback

clean_text = clean_text.replace(".", "")
clean_text = clean_text.replace(",", "")
clean_text = clean_text.replace("!", "")
clean_text = clean_text.replace("?", "")

words = clean_text.split()

word_freq = {}

for word in words:
    if word in word_freq:
        word_freq[word] = word_freq[word] + 1
    else:
        word_freq[word] = 1

stop_words = ["the", "and", "was", "a", "is", "to"]

highest_count = 0
top_word = ""

for word, frequency in word_freq.items():

    if word not in stop_words:
        if frequency > highest_count:
            highest_count = frequency
            top_word = word

print("Top word:", top_word, "-", highest_count, "times")