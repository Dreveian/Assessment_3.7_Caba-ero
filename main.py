# Assessment 3.7: Sorting Algorithms
# Name: Edrian Cabañero
# Sorting method: Bubble Sort

import unicodedata

FULL_NAME = "Edrian Cabañero"

# Order used for sorting. Ñ comes right after N (Filipino alphabet).
ALPHABET = "ABCDEFGHIJKLMNÑOPQRSTUVWXYZ"


def create_array(full_name):
    """Create an array of the letters in the name, without duplicates."""
    letters = []

    # Make sure Ñ is read as a single character
    full_name = unicodedata.normalize("NFC", full_name)

    for name in full_name.upper().split():
        # Exclude any name that contains a symbol
        if not all(character in ALPHABET for character in name):
            continue

        for letter in name:
            # Discard duplicate letters
            if letter not in letters:
                letters.append(letter)

    return letters


def bubble_sort(array):
    """Return a sorted copy of the array using Bubble Sort."""
    result = array.copy()  # keep the unsorted array unchanged
    n = len(result)

    for i in range(n - 1):
        swapped = False

        # The last i letters are already in their correct places
        for j in range(n - 1 - i):
            # Compare two adjacent letters
            if ALPHABET.index(result[j]) > ALPHABET.index(result[j + 1]):
                result[j], result[j + 1] = result[j + 1], result[j]
                swapped = True

        # No swaps means the array is already sorted
        if not swapped:
            break

    return result


unsorted_array = create_array(FULL_NAME)
sorted_array = bubble_sort(unsorted_array)

print("Full Name:     ", FULL_NAME)
print("Unsorted Array:", unsorted_array)
print("Sorted Array:  ", sorted_array)