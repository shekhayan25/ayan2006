# 2.
# <p>Extend 'fest_feedback.py' with a word count. Remove the characters . , ! ? from `feedback` using `replace()`, split it into words with `split()`, and build a dictionary `word_freq` of word counts. Print only the words that appear 2 or more times, with their counts. Make sure your text repeats at least 3 words.</p>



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

print("========== REPEATED WORDS ==========")

for word, frequency in word_freq.items():
    if frequency >= 2:
        print(word, ":", frequency)