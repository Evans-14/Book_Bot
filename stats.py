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
