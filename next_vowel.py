def vowel_count(v):
    vowels = "aeiou"
    count=0
    for char in v:
        if char in vowels:
            count +=1

    return count

print(vowel_count("hello"))