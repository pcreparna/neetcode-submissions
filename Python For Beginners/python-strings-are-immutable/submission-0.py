def remove_fourth_character(word: str) -> str:
    before_char = word[0:3]
    after_char = word[4:]
    return before_char + after_char



# do not modify below this line
print(remove_fourth_character("NeetCode"))
print(remove_fourth_character("Hello"))
