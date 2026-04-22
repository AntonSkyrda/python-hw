def call_counter(func):
    counter = 0

    def wrapper(*args, **kwargs):
        nonlocal counter
        counter += 1
        print(f"Name: {func.__name__} Call: {counter}")
        func(*args, **kwargs)

    return wrapper


@call_counter
def greeting_user(name):
    print(f"Hello {name}")


@call_counter
def hello_world():
    print("Hello world")


greeting_user("John")
hello_world()
hello_world()
greeting_user("Anna")
