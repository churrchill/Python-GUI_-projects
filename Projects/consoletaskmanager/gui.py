from functions import read_from_file, write_to_file
import FreeSimpleGUI as Fs
FILE_NAME = "db_gui.txt"

link = Fs.InputText(tooltip="do something", key="todo")
btn = Fs.Button("Add")
btn_edit = Fs.Button("Edit")
btn_del = Fs.Button("End")

list_bos = Fs.Listbox(values=read_from_file(FILE_NAME), enable_events=True, key="todos", size=(50, 10))
btn_complete = Fs.Button("Complete", key="Complete")
window = Fs.Window(title="To_do_App", layout=[[link, btn], [list_bos, btn_edit, btn_complete], [btn_del]],
                   font=("Helvetica", 13))

while True:
    event, con = window.read()
    print(event)
    print(con)
    match event:
        case "Add":
            command = con["todo"]
            # new_task = input("Enter new task to add: ").capitalize()
            new_task = command.capitalize() + "\n"
            tasks = read_from_file(FILE_NAME)
            tasks.append(new_task)

            write_to_file(FILE_NAME, tasks)
            print(f"Task {new_task.strip()} added")
            window["todos"].update(values=read_from_file(FILE_NAME))
            window["todo"].update(value="")
        case Fs.WINDOW_CLOSED:
            exit()
        case "Edit":
            todo_to_u = con["todos"][0]
            new_todo = con["todo"].title()+"\n"
            todos = read_from_file(FILE_NAME)
            index = todos.index(todo_to_u)
            todos[index] = new_todo
            write_to_file(FILE_NAME, todos)
            window["todos"].update(values=read_from_file(FILE_NAME))

        case "Complete":
            try:
                todo_to_u = con["todos"][0]
                todos = read_from_file(FILE_NAME)
                index = todos.index(todo_to_u)
                todos.pop(index)
                write_to_file(FILE_NAME, todos)
                window["todos"].update(values=read_from_file(FILE_NAME))
                window["todo"].update(value="")
            except IndexError:
                window["todo"].update(value="")

        case "End":
            break
        case "todos":
            window["todo"].update(value=con["todos"][0].strip())



window.close()