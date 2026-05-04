import tkinter as tk
import random
import time
from tkinter import messagebox

# --------------------------
# GLOBAL GAME SETTINGS
# --------------------------

GAME_SIZES = {
    "Easy": (8, 10),
    "Medium": (12, 20),
    "Hard": (16, 40)
}

current_size = GAME_SIZES["Easy"]  # default
timer_running = False
start_time = 0


# =====================================================
#                   CELL CLASS
# =====================================================
class Cell:
    all_cells = []
    mines = set()
    flags_left = 0

    def __init__(self, x, y, is_mine=False):
        self.x = x
        self.y = y
        self.is_mine = is_mine
        self.is_open = False
        self.is_flag = False
        self.button = None
        Cell.all_cells.append(self)

    def create_btn(self, frame):
        btn = tk.Button(
            frame,
            text="",
            width=3,
            height=1,
            bg="white",
            activebackground="#e6e6e6",
            font=("Arial", 13, "bold"),
            command=self.left_click_action
        )
        btn.bind("<Button-3>", self.right_click_action)
        self.button = btn

    def left_click_action(self):
        global timer_running, start_time

        if not timer_running:
            timer_running = True
            start_time = time.time()
            update_timer()

        if self.is_flag:
            return

        if self.is_mine:
            self.show_mine()
            messagebox.showerror("💥 Взрыв!", "Вы нажали на мину!")
            restart_game()
        else:
            self.open_cell()
            if check_win():
                messagebox.showinfo("🎉 Победа!", "Вы успешно прошли минное поле!")
                restart_game()

    def right_click_action(self, event):
        if self.is_open:
            return

        if not self.is_flag and Cell.flags_left > 0:
            self.is_flag = True
            self.button.config(text="🚩", fg="red")
            Cell.flags_left -= 1
            update_flag_label()
        elif self.is_flag:
            self.is_flag = False
            self.button.config(text="")
            Cell.flags_left += 1
            update_flag_label()

    def open_cell(self):
        if self.is_open:
            return

        self.is_open = True
        surrounding = count_mines(self.x, self.y)

        if surrounding == 0:
            self.button.config(text="", bg="#e6e6e6", relief=tk.SUNKEN)
            open_empty_zone(self.x, self.y)
        else:
            colors = ["#007AFF", "#34C759", "#FF9500", "#FF3B30"]
            color = colors[min(surrounding - 1, len(colors) - 1)]
            self.button.config(
                text=str(surrounding),
                fg=color,
                bg="#e6e6e6",
                relief=tk.SUNKEN
            )

    def show_mine(self):
        for cell in Cell.all_cells:
            if cell.is_mine:
                cell.button.config(text="💣", bg="#ffcccc")


# =====================================================
#                   GAME LOGIC
# =====================================================

def count_mines(x, y):
    count = 0
    for dx in [-1, 0, 1]:
        for dy in [-1, 0, 1]:
            if dx == 0 and dy == 0:  # Пропускаем саму клетку
                continue
            if (x + dx, y + dy) in Cell.mines:
                count += 1
    return count


def open_empty_zone(x, y):
    for cell in Cell.all_cells:
        if abs(cell.x - x) <= 1 and abs(cell.y - y) <= 1:
            if not cell.is_open and not cell.is_mine:
                cell.open_cell()


def check_win():
    for c in Cell.all_cells:
        if not c.is_mine and not c.is_open:
            return False
    return True


def update_flag_label():
    flag_label.config(text=f"🚩 Флаги: {Cell.flags_left}")


def update_timer():
    if not timer_running:
        return
    elapsed = int(time.time() - start_time)
    timer_label.config(text=f"⏱ Время: {elapsed} сек")
    root.after(500, update_timer)


# =====================================================
#                   GAME RESTART
# =====================================================

def restart_game():
    global timer_running, start_time
    timer_running = False
    start_time = 0
    for widget in root.winfo_children():
        widget.destroy()
    show_menu()


# =====================================================
#                   START GAME
# =====================================================

def start_game(size, mines):
    global flag_label, timer_label, game_frame, timer_running, start_time, root
    timer_running = False
    start_time = 0
    Cell.all_cells = []
    Cell.mines = set()
    Cell.flags_left = mines

    # Пересчитываем размер окна
    button_size = 40
    window_size = size * button_size + 100
    root.geometry(f"{window_size}x{window_size + 80}")

    root.configure(bg="white")

    # Header UI
    header = tk.Frame(root, bg="white")
    header.pack(pady=10)

    flag_label = tk.Label(header, text=f"🚩 Флаги: {mines}", font=("Arial", 14), bg="white")
    flag_label.pack(side=tk.LEFT, padx=20)

    timer_label = tk.Label(header, text="⏱ Время: 0 сек", font=("Arial", 14), bg="white")
    timer_label.pack(side=tk.RIGHT, padx=20)

    # Game board
    game_frame = tk.Frame(root, bg="white")
    game_frame.pack()

    for x in range(size):
        for y in range(size):
            cell = Cell(x, y)
            cell.create_btn(game_frame)
            cell.button.grid(row=x, column=y)

    # Place mines
    while len(Cell.mines) < mines:
        mx = random.randint(0, size - 1)
        my = random.randint(0, size - 1)
        if (mx, my) not in Cell.mines:
            Cell.mines.add((mx, my))
            for c in Cell.all_cells:
                if c.x == mx and c.y == my:
                    c.is_mine = True


# =====================================================
#               MAIN MENU (APPLE STYLE)
# =====================================================

def show_menu():
    root.configure(bg="white")

    title = tk.Label(
        root,
        text="MINESWEEPER 2025",
        font=("Helvetica Neue", 32, "bold"),
        bg="white",
        fg="#007AFF"
    )
    title.pack(pady=40)

    btn_frame = tk.Frame(root, bg="white")
    btn_frame.pack()

    def create_button(text, command):
        btn = tk.Button(
            btn_frame,
            text=text,
            width=20,
            height=2,
            bg="#007AFF",
            fg="white",
            activebackground="#005BBB",
            activeforeground="white",
            font=("Arial", 14, "bold"),
            command=command
        )
        btn.pack(pady=10)
        return btn

    create_button("Start Game", lambda: start_game(current_size[0], current_size[1]))

    create_button("Difficulty", show_difficulty_menu)

    create_button("Exit", root.quit)


def show_difficulty_menu():
    for widget in root.winfo_children():
        widget.destroy()

    root.configure(bg="white")

    title = tk.Label(
        root,
        text="Выберите сложность",
        font=("Helvetica Neue", 26, "bold"),
        bg="white",
        fg="#007AFF"
    )
    title.pack(pady=40)

    def choose(level):
        global current_size
        current_size = GAME_SIZES[level]
        restart_game()

    frame = tk.Frame(root, bg="white")
    frame.pack()

    def button(text, level):
        tk.Button(
            frame, text=text, width=20, height=2,
            bg="#007AFF", fg="white",
            font=("Arial", 14, "bold"),
            command=lambda: choose(level)
        ).pack(pady=10)
    button("Easy (8x8, 10 mines)", "Easy")
    button("Medium (12x12, 20 mines)", "Medium")
    button("Hard (16x16, 40 mines)", "Hard")


# =====================================================
#                       RUN
# =====================================================

root = tk.Tk()
root.title("Minesweeper — Definitive Edition by Бен")
root.geometry("600x600")
root.resizable(False, False)

show_menu()

root.mainloop()

