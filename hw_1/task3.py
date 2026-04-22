numbers = [22, 3, 5, 2, 8, 2, -23, 8, 23, 5]


def print_list(input_list: list) -> None:
    for element in input_list:
        print(element, end=" ")


def print_greatest_number(a: int, b: int, c: int) -> None:
    print(max(a, b, c))


def print_greatest_return_lowest_number(*args) -> int:
    print(max(args))
    return min(args)


def return_max(numbers_in: list[int]) -> int:
    return max(numbers_in)


def return_min(numbers_in: list[int]) -> int:
    return min(numbers_in)


def return_sum(numbers_in: list[int]) -> int:
    return sum(numbers_in)


def return_average(numbers_in: list[int]) -> float:
    return sum(numbers_in) / len(numbers_in)


print_list(numbers)
print("##################################################################")
print_greatest_number(45, 6, -2)
print("##################################################################")
result = print_greatest_return_lowest_number(3, 7, 1, 9)
print(result)
print("##################################################################")
max_ = return_max(numbers)
min_ = return_min(numbers)
print(max_, min_)
print("##################################################################")
sum_ = return_sum(numbers)
print(sum_)
print("##################################################################")
average = return_average(numbers)
print(average)
