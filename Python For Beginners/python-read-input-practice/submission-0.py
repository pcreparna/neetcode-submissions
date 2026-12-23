def add_two_numbers() -> int:
    sum = 0
    input_value = input()
    my_list = input_value.split(",")
    for element in my_list:
        sum = sum + int(element)
    return sum

    



# do not modify below this line
print(add_two_numbers())
print(add_two_numbers())
print(add_two_numbers())
print(add_two_numbers())
