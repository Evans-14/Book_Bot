def get_num_words(text):
    text = text.split()
    counted_text = len(text)

    return counted_text

def get_num_char(text):
    lower_text = text.lower()
    char_dict = {}
    for char in lower_text:
        if char in char_dict:
            char_dict[char] += 1
        else:
            char_dict[char] = 1
    return char_dict

def sort_on(character:tuple[str,int]):
    return character[1]

def char_dict_to_sorted_list(char_dict):
    char_list = []
    for char in char_dict:
        count = char_dict[char]
        char_list.append((char, count))
    sorted_list = sorted(char_list, reverse=True, key=sort_on)
    return sorted_list
