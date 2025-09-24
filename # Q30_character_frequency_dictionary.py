# Q30_character_frequency_dictionary
text = input("Enter a string: ")
freq = {}

for char in text:               # loop through each character
    if char in freq:            # if character already exists
        freq[char] += 1         # increase count
    else:
        freq[char] = 1          # add character with count 1

print("Character frequency dictionary:", freq)
