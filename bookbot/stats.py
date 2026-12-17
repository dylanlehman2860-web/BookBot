def get_num_words(text):
    words = text.split()
    number_of_words = len(words)
    return (number_of_words)

def get_num_char(text: str) -> dict[str, int]:
    chars = {}
    for i in text:
        lowered = i.lower()
        if lowered in chars:
            chars[lowered] += 1
        else:
            chars[lowered] = 1
    return chars

def sort_on(item):
    return item[1]

def chars_dict_to_sorted_list(get_num_char):
    sorted_list = []
    for char in get_num_char:
        count = get_num_char[char]
        sorted_list.append((char, count))
    sorted_list = sorted(sorted_list, reverse=True, key=sort_on)
    return sorted_list
