def add_task_to_file(file_path):

    new-task = "Celebrate small wins with a cookie."

    with open(file_path, "a", encoding="utf-8") as f:
        f.write("\n" + new_task)

add_task_to_file(r"week_9\tasks.txt")