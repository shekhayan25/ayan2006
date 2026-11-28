# 1.
# <p>Create 'fest_feedback.py' with a string `feedback` of at least 60 lowercase words, made of 5 invented visitor comments about a fictional college fest. Build a dictionary `char_freq` that counts how many times each letter appears, ignoring spaces and punctuation, and print every letter and its count in alphabetical order. Hint: `ch.isalpha()` filters letters; check `if ch in char_freq` before adding one to a count. Constraint: Count with a for loop; do not use `count()`.</p>




feedback = """
the college fest was amazing and the music was wonderful
the food was tasty and the decorations were beautiful
the dance performance was energetic and the crowd was happy
the games were exciting and the volunteers were helpful
the college fest was memorable and the music was fantastic
"""

char_freq = {}

for ch in feedback:
    if ch.isalpha():
        if ch in char_freq:
            char_freq[ch] = char_freq[ch] + 1
        else:
            char_freq[ch] = 1

print("========== CHARACTER FREQUENCY ==========")

for ch in sorted(char_freq):
    print(ch, ":", char_freq[ch])