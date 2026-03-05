import tkinter as tk
import random

PASSWORD = "1538727502457295729"

def check_password(entry, window):
    if entry.get() == PASSWORD:
        root.destroy()
    else:
        # При ошибке — 10 классических окон врассыпную
        for _ in range(40):
            create_hydra_window()

def on_close_attempt(current_window):
    current_window.destroy()
    # При закрытии — 10 классических окон врассыпную
    for _ in range(10):
        create_hydra_window()

def create_hydra_window():
    window = tk.Toplevel()
    window.title("VIRUS")
    # Классический серый цвет или черный — по желанию. Оставил черный.
    window.config(bg="black")
    
    # ПРИНУДИТЕЛЬНО ПОВЕРХ ВСЕХ
    window.attributes("-topmost", True)

    # РАЗМЕРЫ
    w, h = 300, 150
    
    # ГЕНЕРИРУЕМ РАНДОМНЫЕ КООРДИНАТЫ
    # Считываем размер экрана
    screen_w = window.winfo_screenwidth()
    screen_h = window.winfo_screenheight()
    
    x = random.randint(0, max(0, screen_w - w))
    y = random.randint(0, max(0, screen_h - h))
    
    # УСТАНАВЛИВАЕМ ГЕОМЕТРИЮ
    window.geometry(f"{w}x{h}+{x}+{y}")
    
    # ВАЖНО: обновляем окно, чтобы оно не "залипло" в одной точке
    window.update()

    # Контент
    tk.Label(window, text="ВВЕДИТЕ ПАРОЛЬ:", bg="black", fg="red", font=("Arial", 10, "bold")).pack(pady=10)
    
    entry = tk.Entry(window, show="*", bg="#1a1a1a", fg="red", insertbackground="red", bd=1)
    entry.pack(pady=5)
    entry.focus_set() 

    tk.Button(window, text="РАЗБЛОКИРОВАТЬ", bg="black", fg="red", bd=1,
              command=lambda: check_password(entry, window)).pack(pady=15)

    # При попытке закрыть стандартный крестик — спавним еще
    window.protocol("WM_DELETE_WINDOW", lambda: on_close_attempt(window))

root = tk.Tk()
root.withdraw() # Прячем главное окно

create_hydra_window() # Первое окно
root.mainloop()
