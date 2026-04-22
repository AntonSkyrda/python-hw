import copy

list_ = [22, 3, 5, 2, 8, 2, -23, 8, 23, 5]


def min_of_list(input_list: list[int]) -> int:
    return min(input_list)


def uniq_list(input_list: list) -> list:
    return list(set(input_list))


def change_list(input_list: list) -> list:
    result = copy.copy(input_list)
    for i in range(3, len(input_list), 4):
        result[i] = "X"

    return result


def print_square(num: int) -> None:
    if num <= 0:
        return

    for i in range(num):
        if i == 0 or i == num - 1:
            print("*" * num)
        else:
            print("*" + " " * (num - 2) + "*")


def print_multiplication_table():
    num = 2
    while num < 10:
        for i in range(1, 11):
            print(f"{num} * {i} = {num * i}")
        num += 1


while True:
    print("1)Find the lowest number")
    print("2)Clean duplicates")
    print("3)Change every 4th index to 'X'")
    print("4)Print square")
    print("5)Print multiplication table")
    print("6)Exit program")
    user_input = input("Enter a number of action: ")

    match user_input:
        case "1":
            print(min_of_list(list_))
        case "2":
            print(uniq_list(list_))
        case "3":
            print(change_list(list_))
        case "4":
            print_square(5)
        case "5":
            print_multiplication_table()
        case "6":
            break
