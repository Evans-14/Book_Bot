import sys
from stats import get_num_words, get_num_char, char_dict_to_sorted_list

def get_book_text(path_to_file):
    with open(path_to_file) as f:
        file_content = f.read()
        return file_content

def print_report(book_path,count,sorted_chars):
    print("================BOOKBOT======================")
    print(f"Analysing book found at {book_path}...")
    print("-------------word Count-------------------")
    print(f"Found {count} total words")
    print("------------Character Count-------------------")
    for char,count in sorted_chars:
        if not char.isalpha():
            continue
        print(f"{char}: {count}")
    print("==============END============")





def main():
    if len(sys.argv) < 2:
        print("Usage: python3 main.py <path_to_book>")
        sys.exit(1)
    book_path = sys.argv[1]
    book_text = get_book_text(book_path)
    count = get_num_words(book_text)
    char_count = get_num_char(book_text)
    sorted_chars = char_dict_to_sorted_list(char_count)
    #print(f"Found {count} total words")
    # print(char_count)
    #print(sorted_chars)
    print_report(book_path,count,sorted_chars)


main()
