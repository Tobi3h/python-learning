def is_isogram(string):
    seen = set()

    for character in string.lower():
        if character in "- ":
            continue
        if character in seen:
            return False
        seen.add(character)

    return True
