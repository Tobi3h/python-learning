def rotate(text, key):
    result = ""

    for character in text:
        if character.isalpha():
            base = ord("A") if character.isupper() else ord("a")
            shifted = (ord(character) - base + key) % 26
            result += chr(base + shifted)
        else:
            result += character

    return result     
