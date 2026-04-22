import re

st = "as 23 fdfdg544"


def find_numbers(input_string: str) -> None:
    result = re.findall(r"\d", input_string)
    print(",".join(result))


def find_digits(input_string: str) -> None:
    result = re.findall(r"\d+", input_string)
    print(",".join(result))


find_numbers(st)
find_digits(st)
