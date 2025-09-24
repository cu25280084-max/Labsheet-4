# Q24_invert_dictionary
Dictionary = {'Ram': 85, 'Sita': 90, 'Mohan': 75}
new = {}

for key, value in Dictionary.items():  # loop through key-value pairs
    new[value] = key                    # invert key and value

print("Inverted dictionary:", new)
