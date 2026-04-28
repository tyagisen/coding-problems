def palindrom(num):
    left = 0
    right=len(num)-1
    while left<right:
        if num[left] != num[right]:
            return False
        left+=1
        right-=1
    return True

print(palindrom("soses"))