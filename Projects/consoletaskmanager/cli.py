from time import strftime
from functions import read_from_file, write_to_file

FILE_NAME = "db.txt"
print(strftime("%b %d, %Y %H:%M:%S"))
while True:
    command = input("Enter Show, update, add, complete to interact with App eg. add/comp newtask: ").lower()
    if command.startswith("add"):
        # new_task = input("Enter new task to add: ").capitalize()
        new_task = " ".join(command.split(" ")[1:]).capitalize()
        new_task += "\n"
        tasks = read_from_file(FILE_NAME)
        tasks.append(new_task)

        write_to_file(FILE_NAME, tasks)

    if command.startswith("show"):
        tasks = read_from_file(FILE_NAME)
        for i, v in enumerate(tasks):
            print(f"{i+1}-{v}", end="")

    if command.startswith("end"):
        break

    if command.startswith("com"):
        # index = int(input("Enter a Index Number to finish eg 1: "))
        index = int(command.split(" ")[-1])
        tasks = read_from_file(FILE_NAME)
        print(f"{tasks.pop(index-1).strip()} has been removed")
        write_to_file(FILE_NAME, tasks)

    if command.startswith("update"):
        # upd_com = input("Enter a Index Number to update eg. update 1 newtask: ")
        index = command.split(" ")[1]
        task = " ".join(command.split(" ")[2:]).capitalize()
        index = int(index)
        tasks = read_from_file(FILE_NAME)
        print(f"{tasks[index-1].strip()} has been replaced" )
        tasks[index-1] = task+"\n"
        write_to_file(FILE_NAME, tasks)





