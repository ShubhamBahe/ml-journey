
# # ====================== TEXT & DATA ANALYZER ====================== #

# text = input("Enter a paragraph you want to analyze: ")

# # Normalize sentence-ending punctuation
# clean_text = text.replace("!", ".").replace("?", ".")

# # Split text into words
# words = clean_text.split()

# # Count sentences
# sentences = clean_text.split(".")
# total_sentences = 0

# for sen in sentences:
#     if sen.strip() != "":
#         total_sentences += 1

# # Clean words (lowercase and remove punctuation)
# cleaned_words = []

# for word in words:
#     word = word.lower()
#     word = word.strip(".,!?")
    
#     if word != "":
#         cleaned_words.append(word)

# # Count unique words
# unique_words = set(cleaned_words)
# unique_count = len(unique_words)

# # Count word frequency
# frequency = {}

# for word in cleaned_words:
#     if word in frequency:
#         frequency[word] += 1
#     else:
#         frequency[word] = 1

# # Find words longer than 4 characters
# long_words = [word for word in cleaned_words if len(word) > 4]

# # Store analysis results
# result = {
#     "characters": len(text),
#     "words": len(words),
#     "sentences": total_sentences,
#     "unique_words": unique_count
# }

# # Display analysis
# print("\n========== TEXT ANALYSIS ==========")

# for key, value in result.items():
#     print(f"Total {key}: {value}")

# print("===================================")

# # Display unique words
# print("\nUnique Words:")
# print(sorted(unique_words))

# # Display word frequency
# print("\nWord Frequency:")

# for word, count in frequency.items():
#     print(f"{word}: {count}")

# # Display long words
# print("\nWords longer than 4 characters:")
# print(long_words)

# print("\n===================================")

text = "i love python and i love ml"
words = text.split()
letters = {}

for word in words :
  if word in letters:
    letters[word] += 1
  else:
    letters[word] = 1

print(letters)

 

