from stats import get_num_char, get_num_words, chars_dict_to_sorted_list
import sys
def get_book_text(path):
    with open(path) as f:
        return f.read()
def main():
    if len(sys.argv) < 2:
        print("Usage: python3 main.py <path_to_book>")
        sys.exit(1)

    book_path = sys.argv[1]
    text = get_book_text(book_path)
    chars_dict = get_num_char(text)
    num_words = get_num_words(text)
    char_sorted = chars_dict_to_sorted_list(chars_dict)
    print_report(book_path, num_words, char_sorted)
def print_report(book_path, word_count, char_sorted):
    print("============ BOOKBOT ============")
    print(f"Analyzing book found at {book_path}...")
    print("----------- Word Count ----------")
    print(f"Found {word_count} total words")
    print("--------- Character Count -------")
    for char, count in char_sorted:
        if char.isalpha():
            print(f"{char}: {count}")


    print("============= END ===============")
main()
