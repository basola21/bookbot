from collections import defaultdict


def count_words(sentence: str) -> int:
    return len(sentence.split())


def count_letter_occurence(sentence: str) -> dict[str:int]:
    sentence = sentence.lower().replace(" ", "")

    char_dict: dict[str, int] = defaultdict(int)

    for c in sentence:
        char_dict[c] = char_dict[c] + 1

    return char_dict


def transform_dict(data: dict[str, int]) -> list[dict[any:any]]:
    output = []
    for char, count in data.items():
        row = {"char": char, "count": count}
        output.append(row)
    output.sort(key=lambda x: x["count"], reverse=True)
    return output
