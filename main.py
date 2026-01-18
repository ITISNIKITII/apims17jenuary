import tkinter as tk
from tkinter import messagebox
import os
import sys

def resource_path(relative_path):
    try:
        base_path = sys._MEIPASS
    except Exception:
        base_path = os.path.abspath(".")
    return os.path.join(base_path, relative_path)

def show(title, text, img_name):
    lbl_title.config(text=title)
    lbl_desc.config(text=text)
    try:
        path = resource_path(f"images/{img_name}")
        photo = tk.PhotoImage(file=path)
        small_photo = photo.subsample(2, 2)
        lbl_img.config(image=small_photo)
        lbl_img.image = small_photo
    except:
        lbl_img.config(image="", text="[Ошибка загрузки картинки]")

root = tk.Tk()
root.title("Перекресток")
root.geometry("600x600")

messagebox.showinfo("Привет", "Добро пожаловать в игру 'Перекресток'!")

lbl_img = tk.Label(root, bg="white", width=400, height=300)
lbl_img.pack(pady=10)

lbl_title = tk.Label(root, text="Главное меню", font=("Arial", 16, "bold"))
lbl_title.pack()

lbl_desc = tk.Label(root, text="Выбери пункт меню выше", font=("Arial", 12), wraplength=400)
lbl_desc.pack(pady=10)

menu_bar = tk.Menu(root)

file_m = tk.Menu(menu_bar, tearoff=0)
file_m.add_command(label="Выход", command=root.quit)
menu_bar.add_cascade(label="Файл", menu=file_m)

sv_m = tk.Menu(menu_bar, tearoff=0)
sv_m.add_command(label="Транспортный", command=lambda: show("Транспортный", "Для машин: красный, желтый, зеленый.", "car.png"))
sv_m.add_command(label="Пешеходный", command=lambda: show("Пешеходный", "Для людей: красный и зеленый человечки.", "p_light.png"))
menu_bar.add_cascade(label="Светофоры", menu=sv_m)

pr_m = tk.Menu(menu_bar, tearoff=0)
pr_m.add_command(label="Регулируемый", command=lambda: show("Регулируемый", "Здесь работает светофор.", "cross1.png"))
pr_m.add_command(label="Негурелируемый", command=lambda: show("Негурелируемый", "Смотри по сторонам, светофора нет!", "cross2.png"))
menu_bar.add_cascade(label="Перекрестки", menu=pr_m)

zn_m = tk.Menu(menu_bar, tearoff=0)
zn_m.add_command(label="Переход", command=lambda: show("Пешеходный переход", "Место, где можно перейти дорогу.", "zebra.png"))
zn_m.add_command(label="Дети", command=lambda: show("Дети", "Осторожно! Рядом дети.", "kids.png"))
menu_bar.add_cascade(label="Знаки", menu=zn_m)

root.config(menu=menu_bar)

frame_nav = tk.Frame(root)
frame_nav.pack(side="bottom", fill="x", pady=20)
tk.Button(frame_nav, text="Назад", width=15).pack(side="left", padx=50)
tk.Button(frame_nav, text="Вперед", width=15).pack(side="right", padx=50)

root.mainloop()
