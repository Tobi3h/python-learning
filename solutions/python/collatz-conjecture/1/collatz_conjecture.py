def steps(number):
    if type(number) == int and number > 0:
        step = 0
        while number != 1:
            if number%2 == 0:
                number //= 2
            else:
                number = 3*number + 1
            step+=1
        return step
    else:
        raise ValueError("Only positive integers are allowed")
