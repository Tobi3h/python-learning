def equilateral(sides):
    if is_triangle(sides):
        a,b,c = sides
        return  a == b == c
    return False

def isosceles(sides):
    if is_triangle(sides):
        return  len(set(sides)) < 3
    return False



def scalene(sides):
    if is_triangle(sides):
        return len(set(sides)) == 3
    return False

def is_triangle(sides):
    a, b, c = sides
    return a > 0 and b > 0 and c > 0 and a + b > c and a + c > b and b + c > a
