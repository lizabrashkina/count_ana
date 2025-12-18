def count_seq(string):
    """
    Count the number of non-overlapping occurrences of the sequence 'ana' 
    in the input string, case-insensitive.

    Parameters:
        string (str): The string to search in.

    Returns:
        int: Number of non-overlapping 'ana' sequences found.
    """
    string = string.lower()
    count = 0
    i = 0
    while i < len(string)-2:
        if string[i] == "a" and string[i+1] == "n" and string[i+2] == "a":
            count += 1
            i += 3
        else:
            i += 1
    return count

print(count_seq("banana"))
