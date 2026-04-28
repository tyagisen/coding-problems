def palindrom(val):
    result = ""
    for valu in val:
        result = valu+result
    if result == val:
        return True
    return False

print(palindrom("madam"))