
from itertools import product

with open('input.txt') as f:
    barcodes = [line.strip() for line in f.readlines()]

print(barcodes)


def check_barcode(code):
    possible_patterns = []
    colours = 'roygbv'

    if '?' in code:

        num_questions = code.count('?')
        for replacement in product(colours, repeat=num_questions):
            new_code = code
            for r in replacement:
                new_code = new_code.replace('?', r, 1)
            for length in range(1, len(new_code) + 1):
                pattern = new_code[:length]
                repeated_pattern = (pattern * (len(new_code) // length + 1))[:len(new_code)]
                if all(c == p or c == '?' for c, p in zip(new_code, repeated_pattern)):
                    # print(f"Pattern {pattern} matches the code {new_code}")
                    possible_patterns.append(pattern)
    else:
        for length in range(1, len(code) + 1):
            pattern = code[:length]
            repeated_pattern = (pattern * (len(code) // length + 1))[:len(code)]
            if all(c == p or c == '?' for c, p in zip(code, repeated_pattern)):
                possible_patterns.append(pattern)


    min_length = min(len(p) for p in possible_patterns)
    for pattern in possible_patterns:
        if len(pattern) == min_length:
            return len(pattern)


cost = 0

for code in barcodes:
    if code.count('?') >= len(code)-1:
        cost += 1
    else:
        print(f"{code} we gonna figure it out")
        cost += check_barcode(code)

print(f"Total cost: {cost}")