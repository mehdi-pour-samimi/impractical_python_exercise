"""Turn a word into its Pig Latin equivlant."""
import sys

VOWELS = 'aeiouy'

while True:
    word = input("Type a word and get its Pig Latin translation: ")
    
    if word[0] in VOWELS:
        Pig_Latin = word + 'way'
    else:
        Pig_Latin = word[1:] + word[0] + 'ay'
    print()
    print("{}".format(Pig_Latin), file=sys.stderr)
    
    try_again = input("\n\nTry again? (Press Enter else n to stop)\n")
    if try_again.lower() == "n":
        sys.exit()