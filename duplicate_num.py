def find_duplicate(my_list):
    seen = set()
    duplicates = set()
    for dup_list in my_list:
        if dup_list in seen:
            duplicates.add(dup_list)
        else:
            seen.add(dup_list)
    return list(duplicates)


my_list = [1,2,3,2,4,1,5]
print(find_duplicate(my_list))