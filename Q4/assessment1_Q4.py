sentence = input("Enter a sentence: ")

# Split into words
words = sentence.split()

# Count total words
total_words = len(words)

# Find the longest word
longest_word = max(words, key=len)

# Display results
print("\n--- RESULTS ---")
print("Total words:", total_words)
print(f"Longest word: {longest_word} ({len(longest_word)} letters)")
print("Uppercase:", sentence.upper())
print("Lowercase:", sentence.lower())
print("Title case:", sentence.title())
print("Reversed:", sentence[::-1])