import sys
from stats import get_num_words, get_char_dict

if len(sys.argv) != 2:
    print("Usage: python3 main.py <path_to_book>")
    sys.exit(1)

filepath = sys.argv[1]
# print(get_num_chars())
# print(get_char_dict(get_num_chars()))


def print_report(filepath):
    print("============ BOOKBOT ============")
    print(f"Analyzing book found at {filepath}...")
    print("----------- Word Count ----------")
    print(get_num_words(filepath))
    print("--------- Character Count -------")
    for entry in get_char_dict(filepath):
        if entry["char"].isalpha():
            print(f"{entry['char']}: {entry['num']}")
    print("============= END ===============")


print_report(filepath)
