#!/usr/bin/env python3
# -*- coding: utf-8 -*-

import time
import os
import shutil

# --- Настройки ---
CLEAR_SCREEN = True
CENTER_TEXT = True
SHOW_TIMER = True  # Показывать секунды в консоли (для теста)
START_DELAY = 3.0  # секунд до начала (время включить песню)
SONG_LENGTH = 120  # длина песни (секунд) — чисто для завершения скрипта

# --- Время появления каждой строки (в секундах от начала трека) ---
# Пример: (время_начала, текст)
lyrics_timed = [
    (0.0, "Я люблю тебя очень"),
    (2.5, "Люблю тебя днем и ночью"),
    (5.0, "Люблю тебя непорочную"),
    (8.0, "Все будет так как захочешь ты"),
    (11.0, "Опять сжигаешь все мосты"),
    (14.0, "И начинаешь все из пустоты"),
    (17.0, "Я тебя убью, убью"),
    (19.0, "Ты знаешь"),
    (21.0, "От того курю, курю и плачу"),
    (25.0, "Я тебя убью, уууууу"),
    (28.0, "Я тебя убью, убью"),
    (31.0, "Ты знаешь"),
    (33.0, "От того курю, курю и плачу"),
    (37.0, "Я тебя убью, ууууу"),
    (41.0, "И даже если уйдешь"),
    (45.0, "И даже когда поймешь"),
    (49.0, "И даже и устанешь, и узнаешь, и совесть придет"),
    (55.0, "(Тебе лучше бежать)"),
    (58.0, "(Лучше бежать)"),
    (61.0, "(Тебе лучше бежать)"),
    (64.0, "(Лучше бежать)"),
    (67.0, "(Тебе лучше бежать)"),
    (70.0, "Я тебя убью, убью"),
    (73.0, "Ты знаешь"),
    (76.0, "От того курю, курю и плачу"),
]

# --- Функции ---
def clear_console():
    if CLEAR_SCREEN:
        os.system("cls" if os.name == "nt" else "clear")

def center_text(text: str) -> str:
    if not CENTER_TEXT:
        return text
    try:
        cols = shutil.get_terminal_size().columns
    except Exception:
        cols = 80
    pad = max((cols - len(text)) // 2, 0)
    return " " * pad + text


def play_auto():
    print("⏳ Подговь песню и включи её через", START_DELAY, "секунд...")
    time.sleep(START_DELAY)
    start_time = time.perf_counter()
    idx = 0
    total_lines = len(lyrics_timed)

    while idx < total_lines:
        now = time.perf_counter() - start_time
        if SHOW_TIMER:
            print(f"\r⏱ {now:05.2f} сек", end="")
        line_time, text = lyrics_timed[idx]
        if now >= line_time:
            clear_console()
            print(center_text(text))
            idx += 1
        time.sleep(0.01)  

    print("\n Все строки показаны!")

if __name__ == "__main__":
    play_auto()
