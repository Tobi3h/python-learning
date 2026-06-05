def response(hey_bob):
    if hey_bob.strip().endswith("?"):
        if hey_bob.isupper():
            return "Calm down, I know what I'm doing!" 
        return "Sure."
    if hey_bob.isupper():
        return "Whoa, chill out!"
    return "Fine. Be that way!" if not hey_bob.strip() else "Whatever."
