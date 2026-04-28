def anagram(input_value, output_value):
    if len(input_value) != len(output_value):
        return False
    count = {}
    for input_val in input_value:

        count[input_val]=count.get(input_val, 0)+1
    print(count)
    for output_val in output_value:
        if output_val not in count:
            return False
        count[output_val] -=1
        if count[output_val]<0:
            return False
    return True

anagram("lession", "appleee")
        
        