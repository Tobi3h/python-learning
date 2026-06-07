def commands(binary_str):
    words = ["wink","double blink","close your eyes","jump"]
    lst_binary =  list(binary_str[::-1])
    result = []
    for index,digit in enumerate(lst_binary[:-1]):
        if digit == "1":
            result.append(words[index]) 
    if lst_binary[-1] == "1":
        result.reverse()
    return result
    
