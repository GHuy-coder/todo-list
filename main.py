from guizero import App, ListBox, TextBox, Box, Text, PushButton

app = App(title="todo", width=600, height=650, bg="#ACE7FF")

FILE = "todo.txt"


box = Box(app, width=400, height=150, layout="grid")
Text(box, text="Công việc: ", size=20, grid=[0, 0])
textbox = TextBox(box, width=15, grid=[1, 0])
textbox.bg = "white"
textbox.text_size = 20


def doc():
    lstbox.clear()
    try:
        with open(FILE, "r", encoding="utf-8") as f:
            for line in f:
                line = line.strip()
                if line:
                    lstbox.append(line)
    except:
        pass


def them():
    text = textbox.value.strip()
    if text:
        lstbox.append(text)
        try:
            with open(FILE, "a", encoding="utf-8") as f:
                f.write(text + "\n")
        except Exception as e:
            print("Lỗi khi ghi file:", e)

        textbox.value = ""


def xoa():
    if lstbox.value:
        item = lstbox.value
        lstbox.remove(item)
        with open(FILE, "w", encoding="utf-8") as f:
            for i in lstbox.items:
                f.write(i + "\n")



add = PushButton(box, text="Thêm", width=10, height=1, grid=[0, 1], command=them)
add.text_size = 20
add.bg = "#BFFCC6"

delete = PushButton(box, text="Xóa", width=10, height=1, grid=[1, 1], command=xoa)
delete.text_size = 20
delete.bg = "#FFABAB"


box2 = Box(app, width=550, height=600, layout="grid")
Text(box2, text="Danh sách:", grid=[0, 0], size=20, align="left")

lstbox = ListBox(box2, items=[], scrollbar=True, width=550, height=500, grid=[0, 1])
lstbox.text_size = 20
lstbox.bg = "white"

doc()
app.display()
