def notebook():
    todo_list: list[str] = []

    def add_todo(task: str) -> None:
        todo_list.append(task)

    def get_all() -> list[str]:
        return todo_list.copy()

    return add_todo, get_all


add_task, get_tasks = notebook()
add_task1, get_tasks2 = notebook()

add_task("Buy meals")
add_task("Meet with friends")

add_task1("Buy coffee")
add_task1("Meet wife")

print(get_tasks())
print("************************")
print(get_tasks2())
