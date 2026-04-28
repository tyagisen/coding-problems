"""
I would use a dictonary because each word can 
be the key and the count can be the value. 
then i loop throguh the words and either increase
the count or set it to 1 if it apprears for the first time.
"""

def fruits(items):
    split_item = items.split()
    my_value = {}
    for item in split_item:
        print(my_value)
        if item in my_value:
            my_value[item] +=1
        else:
            my_value[item]=1
    return my_value



items = "apple banana apple orange banana apple"
print(fruits(items))


