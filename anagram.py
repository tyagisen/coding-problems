def check_anagram(i, o):
    count = {}
    if len(i)!=len(o):
        return False
    for count_value in i:
        if count_value in count:
            count[count_value]+=1
        else:
            count[count_value] =1
    for count_value in o:
        if count_value in count:
            count[count_value]-=1
            if count[count_value]<0:
                return False
        else:
            return False
    return True


print(check_anagram("silent", "listen"))