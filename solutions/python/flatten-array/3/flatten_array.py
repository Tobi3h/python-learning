def flatten(iterable):
    result=[]
    for value in iterable:
        if value is None:
            continue
        if isinstance(value,list):
            result.extend(flatten(value))
        else:
            result.append(value)
    return result
