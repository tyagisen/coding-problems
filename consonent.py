def constonant_letter(l):
    vowel = "aeiou"
    count =0
    for letter in l: 
        if letter not in vowel:
            count +=1
        
    return count


print(constonant_letter("hello"))