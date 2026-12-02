code = input('What is the code? ')
encrypted = code.split()
encrypted_2 = []
irrelevant_words = []
#gets the encrypted code and splits them into words
# also sets variables as a list

for word in encrypted:
    if word in irrelevant_words:
        encrypted_2.append(word)
    else:
        irrelevant_words.append(word)
#checks every word in the split list
#if the word is in the irrelevant words it doesn't get saved
#gets saved if they aren't

print(' '.join(encrypted_2))
#prints the list joined with spaces between the words
