import FreeSimpleGUI as fs
from zip_creator import zip_creator

label1 = fs.Text("Enter File:    ")
input1 = fs.Input()
btn1 = fs.FilesBrowse("choose file", key="file")

label2 = fs.Text("Enter Folder:")
input2 = fs.Input()
btn2 = fs.FolderBrowse("choose Fold", key="folder")
btn3 = fs.Button("Compress")

win = fs.Window("Compreser", layout=[[label1, input1, btn1], [label2, input2, btn2], [btn3]], font=["Helvetica", 15])
while True:
    event, con = win.read()
    print(event, con)
    match event:
        case fs.WINDOW_CLOSED:
            exit()
        case "Compress":
            files = con["file"]
            folder = con["folder"]
            zip_creator(folder, files)
win.close()
