import pandas
nato_df=pandas.read_csv("nato_phonetic_alphabet.csv")
nato_dict={row.letter:row.code for (index,row) in nato_df.iterrows()}

acceptable_word=False
while not acceptable_word:
    try:
        word=(input("Enter a word: ")).upper()
        word_nato=[nato_dict[letter] for letter in word]
    except KeyError:
        print("Please only enter letters of the English alphabet")
    else:
        print(word_nato)
        acceptable_word=True

