def get_num_words(contents):
    return len(contents.split())


def count_characters(text: str) -> dict[str, int]:
    counts = {}

    for char in text:
        char = char.lower()
        counts[char] = counts.get(char, 0) + 1

    return counts


def sort_characters(char_dict: dict[str, int]) -> list[dict]:
    chars_list = []

    for char, count in char_dict.items():
        if char.isalpha():
            chars_list.append({"char": char, "num": count})

    chars_list.sort(reverse=True, key=sort_on)
    return chars_list


def sort_on(dict_item):
    return dict_item["num"]
