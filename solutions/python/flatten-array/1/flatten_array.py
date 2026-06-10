def flatten(iterable):
    result=[]
    for value in iterable:
        if value == None:
            continue
        elif isinstance(value,list):
            result.extend(flatten(value))
        else:
            result.append(value)
    return result
