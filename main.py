import sys

from stats import count_letter_occurence, count_words, transform_dict


def get_book_text(file_path: str) -> str:
    with open(file_path) as f:
        file_content = f.read()
    return file_content


def main():
    args = sys.argv
    if len(args) < 2:
        print("Usage: python3 main.py <path_to_book>")
        sys.exit(1)

    file_path = args[1]
    contents = get_book_text(file_path)
    print(f"Found {count_words(contents)} total words")

    output = transform_dict(count_letter_occurence(contents))

    for row in output:
        print(f"{row['char']}: {row['count']}")


if __name__ == "__main__":
    main()
