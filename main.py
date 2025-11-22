import pandas as pd

nato_alpha = pd.read_csv('day 26/NATO-alphabet-start/nato_phonetic_alphabet.csv')

word = input('Enter a word: ').upper()

nato_alpha_dict = {value.letter : value.code for (key, value) in nato_alpha.iterrows()}

word_to_nato = [nato_alpha_dict[letter] for letter in word if letter in nato_alpha_dict.keys()]

print(word_to_nato)