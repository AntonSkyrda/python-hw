def expanded_form(number: int) -> str:
    digits: list[int] = [int(digit) for digit in str(number)]
    parts: list[int] = [
        digit * 10 ** (len(digits) - index - 1) for index, digit in enumerate(digits)
    ]

    return " + ".join(map(str, parts))


print(expanded_form(1234))
