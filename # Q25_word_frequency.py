# Q25_word_frequency
paragraph = "Ram and Sita went to Ram's house"
words = paragraph.split()   # split paragraph into words
freq = {}

for word in words:
    if word in freq:        # if word already exists
        freq[word] += 1     # increase count
    else:
        freq[word] = 1      # add word with count 1

print("Word frequency in paragraph:", freq)
