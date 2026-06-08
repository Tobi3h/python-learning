def find_anagrams(word, candidates):
    word=word.lower()
    anagrams=[]
    for candidate in candidates:
        if word != candidate.lower():
            if sorted(word) == sorted(candidate.lower()):
                anagrams.append(candidate)
    return anagrams
