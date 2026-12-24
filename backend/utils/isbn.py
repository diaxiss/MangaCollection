
def normalize_isbn(isbn: str) -> str:
    return isbn.replace("-", "").replace(" ", "").upper()


def is_valid_isbn13(isbn: str) -> bool:
    if len(isbn) != 13 or not isbn.isdigit():
        return False

    checksum = sum(
        int(digit) * (1 if i % 2 == 0 else 3)
        for i, digit in enumerate(isbn[:12])
    )

    return (10 - checksum % 10) % 10 == int(isbn[-1])


def is_valid_isbn10(isbn: str) -> bool:
    if len(isbn) != 10:
        return False

    if not isbn[:9].isdigit():
        return False

    if not (isbn[-1].isdigit() or isbn[-1] == "X"):
        return False

    checksum = sum(
        (10 if digit == "X" else int(digit)) * (10 - i)
        for i, digit in enumerate(isbn)
    )

    return checksum % 11 == 0


def isbn10_to_isbn13(isbn: str) -> str:
    base = "978" + isbn[:9]

    checksum = sum(
        int(digit) * (1 if i % 2 == 0 else 3)
        for i, digit in enumerate(base)
    )

    return base + str((10 - checksum % 10) % 10)


def validate_isbn(isbn: str) -> str:
    isbn = normalize_isbn(isbn)

    if is_valid_isbn13(isbn) or is_valid_isbn10(isbn):
        return isbn

    raise ValueError("Invalid ISBN checksum or format")
