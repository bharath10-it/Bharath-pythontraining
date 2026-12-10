def first_and_last(string):
    if len(string) < 2:
        return "String must have at least 2 characters."
    first_char = string[0]
    last_char = string[-1]
    return first_char + last_char