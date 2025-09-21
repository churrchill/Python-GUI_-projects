import FreeSimpleGUI as fs


label1 = fs.Text("Enter Feet:   ")
input1 = fs.Input(key="feet")

label2 = fs.Text("Enter Inches:")
input2 = fs.Input(key="inches")

label3 = fs.Text("", key="disp", text_color="green")

btn = fs.Button("Convert")
win = fs.Window("Convertor", layout=[[label1, input1], [label2, input2], [btn, label3]], font=("Helvetica", 15),
                background_color="grey")
while True:
    event, val = win.read()
    match event:
        case "Convert":
            print(event, val)
            try:
                ans = float(val["feet"]) * 0.3048 + float(val["inches"]) * 0.0254
                win["disp"].update(value=f"{ans} m")
            except ValueError:
                win["disp"].update(value=f"Wrong inputs", text_color="red")
                continue
        case fs.WINDOW_CLOSED:
            exit()
win.close()