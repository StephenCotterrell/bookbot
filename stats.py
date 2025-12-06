def get_book_test(filepath):
    with open(filepath) as f:
        file_contents = f.read()
    return len(file_contents.split())


def get_num_words(filepath):
    return f"Found {get_book_test(filepath)} total words"


def get_num_chars(filepath):
    char_count = {}
    with open(filepath) as f:
        file_contents = f.read()
    for word in file_contents.split():
        for char in word:
            if char.lower() not in char_count:
                char_count[char.lower()] = 1
            else:
                char_count[char.lower()] += 1
    return char_count


def sort_on(items):
    return items["num"]


def get_char_dict(filepath):
    char_count = get_num_chars(filepath)
    char_dict = [{"char": k, "num": v} for k, v in char_count.items()]
    char_dict.sort(reverse=True, key=sort_on)
    return char_dict
