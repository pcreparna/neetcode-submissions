from typing import List

def read_integers() -> List[int]:
    new_list = []
    input_value = input()
    my_list = input_value.split(",")
    for element in my_list:
        new_list.append(int(element))
    return new_list


# do not modify the code below
print(read_integers())
print(read_integers())
print(read_integers())
