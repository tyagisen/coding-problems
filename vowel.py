def vowel_count(v):
    vowels = ("a", "e", "i", "o", "u")
    count = 0
    for word in v:
        
        if word in vowels:
            count+=1
        
    return count


print(vowel_count("hello"))