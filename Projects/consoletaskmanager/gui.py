import functions
import FreeSimpleGUI as fs

label1 = fs.Text("Enter New Files for compress:")
link = fs.Input()
file_upload = fs.FilesBrowse("Upload Files")

label2 = fs.Text("Enter New Files for updates:  ")
link2 = fs.Input()
folder_upload = fs.FolderBrowse("choose folder")

btn = fs.Button("compress")


window = fs.Window(title="To_do_App", layout=[[label1, link, file_upload],[label2, link2, folder_upload], [btn]])
window.read()
window.close()