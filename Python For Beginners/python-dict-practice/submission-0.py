from typing import Dict # this adds type hinting for Dict

def count_characters(word: str) -> Dict[str, int]:
    my_dict={}
    count=0
    my_list=[]
    for i in range(len(word)):
        my_list.append(word[i])
  
    for i in range(len(my_list)):
        for j in range(len(word)):
            if word[j] == my_list[i]:
                count += 1
        my_dict[my_list[i]] = count
        count = 0
    return my_dict





# don't modify below this line
print(count_characters("hello"))
print(count_characters("world"))
print(count_characters("hello world"))
print(count_characters("this is a longer sentence"))
