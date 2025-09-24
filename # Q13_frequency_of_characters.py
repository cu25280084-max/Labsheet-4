# Q13_frequency_of_characters
s = input("Enter a string: ")
freq = {}  

for char in s:
    if char in freq:         # character already exists
        freq[char] += 1      # increment count
    else:
        freq[char] = 1       # first occurrence

print("Frequency of characters:", freq)
