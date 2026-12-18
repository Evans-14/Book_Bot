from stats import get_num_words, get_num_char

def get_book_text(path_to_file):
    with open(path_to_file) as f:
        file_content = f.read()
        return file_content



def main():
    book_text = get_book_text("/home/evansk/workspace/evansk/BookBot/books/frankenstein.txt")
    count = get_num_words(book_text)
    dictionary = get_num_char(book_text)
    print(f"Found {count} total words")
    print(dictionary)


main()
