def append(list1, list2):
    return list1 + list2


def concat(lists):
    result =[]
    for value in lists:
        result+=value
    return result


def filter(function, list):
    return [value for value in list if function(value)]


def length(list):
    return sum(1 for _ in list)


def map(function, list):
    return [function(value) for value in list]


def foldl(function, list, initial):
    result=initial
    for value in list:
        result = function(result,value)
    return result


def foldr(function, list, initial):
    result=initial
    for value in list[::-1]:
        result = function(result,value)
    return result


def reverse(list):
    return list[::-1]
