def is_pangram(sentence):
    letters ={'a','b','c','d','e','f','g','h','i','j','k','l','m','n','o','p','q','r','s','t','u','v','w','x','y','z'}
    sentence_set = set(sentence.lower())
    if letters  <= sentence_set:
        return True
    return False
