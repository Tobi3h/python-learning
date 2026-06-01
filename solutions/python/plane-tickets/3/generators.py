"""Functions to automate Conda airlines ticketing system."""


from turtle import position


def generate_seat_letters(number):
    """Generate a series of letters for airline seats.

    Parameters:
        number (int): Total number of seat letters to be generated.

    Returns:
        generator: A generator that yields seat letters.

    Note:
        Seat letters are generated from A to D.
        After D the sequence starts again with A.
        For example: A, B, C, D, A, B

    """

    letters = ["A", "B", "C", "D"]
    for step in range(number):
        yield letters[step % 4]


def generate_seats(number):
    """Generate a series of identifiers for airline seats.

    Parameters:
        number (int): The total number of seats to be generated.

    Returns:
        generator: A generator that yields seat numbers.

    Note:
        A seat number consists of the row number and the seat letter.
        There is no row 13, and each row has 4 seats.

        Seats should be sorted from low to high.
        For example: 3C, 3D, 4A, 4B

    """
    letters = ["A","B","C","D"]
    counter = 1
    for seat in  range(number):
        if seat == 12:
            continue
        for letter in letters:
            if counter <= number:
                yield str(seat + 1) + letter
                counter += 1
            else:
                break
   


def assign_seats(passengers):
    """Assign seats to passengers.

    Parameters:
        passengers (list[str]): A list of strings containing names of passengers.

    Returns:
        dict: With passenger names as keys and seat numbers as values.
        Example output: {"Adele": "1A", "Björk": "1B"}

    """

    passengers_seats={}
    seat_generator = generate_seats(len(passengers))
    for passenger in passengers:
        passengers_seats[passenger] = next(seat_generator)
    return passengers_seats



def generate_codes(seat_numbers, flight_id):
    """Generate codes for a ticket.

    Parameters:
        seat_numbers (list[str]): A list of seat numbers.
        flight_id (str): A string containing the flight identifier.

    Returns:
        generator: A generator that yields 12 character long ticket codes.

    """

    for seat_number in seat_numbers:
        ticket_number = seat_number + flight_id
        while len(ticket_number) < 12:
            ticket_number += "0"
        yield ticket_number