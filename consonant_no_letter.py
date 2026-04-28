def consonant_letter(l):
    vowels= "aeiou"
    count = 0

    for letter in l:
        if letter.isalpha() and letter not in vowels:
            count +=1
    return count

print(consonant_letter("hello12233"))