def line_up(name, number):
    ending=['st','nd','rd']
    spec_ending = [11,12,13]
    if (number % 10) > 3 or (number % 10 )== 0 or number%100 in spec_ending :
        return f"{name}, you are the {number}th customer we serve today. Thank you!"
    
    for index, value in enumerate(ending):
        if number % 10 == index + 1:
            return f"{name}, you are the {number}{value} customer we serve today. Thank you!"
    return None
    
