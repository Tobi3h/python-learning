def sum_of_multiples(limit, multiples):
    return sum(
        {
            point
            for multiple in multiples
            if multiple != 0
            for point in range(multiple, limit, multiple)
        }
    )