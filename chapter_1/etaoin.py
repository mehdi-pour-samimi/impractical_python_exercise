"""Map letters from string into dictionary & print bar chart of frquency."""
import sys
import pprint
from collections import defaultdict

#text should be a short phrase for bars to fit in idle window

sentence = input("Enter your sentence here: ")


ALPHABET = 'abcdefghijklmnopqrstuvwxyz'

#defaultdict module lets you make dictionary keys
mapped = defaultdict(list)
for character in sentence:
    character = character.lower()
    if character in ALPHABET:
        mapped[character].append(character)
        
#pprint lets you print stacked output
print("\nYou may need to stretch console window if text wrapping occurs.\n")
print("sentence = ", end='')
print("{}\n".format(sentence), file=sys.stderr)
pprint.pprint(mapped, width=110)