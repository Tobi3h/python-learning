def is_valid(isbn):
    isbn = isbn.replace("-", "").replace(" ", "")

    if len(isbn) != 10:
        return False

    total = 0

    for index, character in enumerate(isbn):
        if character == "X":
            if index != 9:  
                return False
            value = 10
        elif character.isdigit():
            value = int(character)
        else:
            return False

        total += value * (10 - index)

    return total % 11 == 0