# 3.
# Build a function reverse_message(message) that reverses any string passed to it, similar to how WhatsApp displays reversed text stickers.<br><br><em><strong>Constraint:</strong> Do not use Python's built-in reversed() or [::-1] slicing shortcut.</em>



def reverse_message(message):
    result = ""
    for char in message:
        result = char + result
    return result

text = input("Enter a message: ")
print("Reversed message:", reverse_message(text))