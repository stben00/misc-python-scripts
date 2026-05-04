#!/usr/bin/env python3
# -*- coding: utf-8 -*-

import time
import os
import shutil
from pathlib import Path
from typing import List, Dict, Tuple

# -------------------
# Настройки (можешь менять)
# -------------------
DEFAULT_DELAY = 0.9  # сек — базовый интервал между строками
PAUSE_AFTER_SECTION = 0.4  # небольшая пауза после каждой строки (доп. естественность)
OUTPUT_SRT = "lyrics.srt"
CLEAR_SCREEN = True  # очищать экран между строками (True для записи видео)
CENTER_TEXT = True   # центрировать строку на экране

# Индивидуальные задержки: ключ — подстрока или точное совпадение строки,
# значение — задержка (в секундах) которая будет использована вместо DEFAULT_DELAY.
# Например: длинные строки или припевы можно держать дольше.
custom_delays: Dict[str, float] = {
    "Оууу": 1.2,
    "Я тебя убью, убью": 1.1,
    "(Тебе лучше бежать)": 1.0,
    "(Лучше бежать)": 1.0,
    "Я люблю тебя очень": 1.2,
    "От того курю, курю и плачу": 1.1,
}

# Твой текст — список строк в том порядке, в котором они должны появляться
lyrics: List[str] = [
    "Я люблю тебя очень",
    "Люблю тебя днем и ночью",
    "Люблю тебя непорочную",
    "Все будет так как захочешь ты",
    "Опять сжигаешь все мосты",
    "И начинаешь все из пустоты",
    "Я тебя убью, убью",
    "Ты знаешь",
    "От того курю, курю и плачу",
    "Я тебя убью, уууууу",
    "Я тебя убью, убью",
    "Ты знаешь",
    "От того курю, курю и плачу",
    "Я тебя убью, ууууу",
    "И даже если уйдешь",
    "И даже когда поймешь",
    "И даже и устанешь, и узнаешь, и совесть придет",
    "(Тебе лучше бежать)",
    "(Лучше бежать)",
    "(Тебе лучше бежать)",
    "(Лучше бежать)",
    "(Тебе лучше бежать)",
    "Я тебя убью, убью",
    "Ты знаешь",
    "От того курю, курю и плачу"
]

# -------------------
# Вспомогательные функции
# -------------------
def get_delay_for_line(line: str) -> float:
    """Возвращает задержку для строки: смотрим custom_delays по наличию подстроки."""
    for key, val in custom_delays.items():
        if key in line:
            return val
    return DEFAULT_DELAY

def clear_console():
    if not CLEAR_SCREEN:
        return
    os.system("cls" if os.name == "nt" else "clear")

def center_text_for_terminal(text: str) -> str:
    """Центрует текст по ширине терминала (горизонтально)."""
    if not CENTER_TEXT:
        return text
    try:
        cols = shutil.get_terminal_size().columns
    except Exception:
        cols = 80
    text_lines = text.splitlines()
    centered = []
    for ln in text_lines:
        pad = max((cols - len(ln)) // 2, 0)
        centered.append(" " * pad + ln)
    return "\n".join(centered)

def make_srt(entries: List[Tuple[float, float, str]], out_path: str = OUTPUT_SRT):
    """Генерирует SRT по списку (start, end, text)."""
    def fmt(t: float) -> str:
        # t в секундах -> "HH:MM:SS,mmm"
        hours = int(t // 3600)
        minutes = int((t % 3600) // 60)
        seconds = int(t % 60)
        ms = int((t - int(t)) * 1000)
        return f"{hours:02d}:{minutes:02d}:{seconds:02d},{ms:03d}"

    lines = []
    for i, (start, end, text) in enumerate(entries, 1):
        lines.append(str(i))
        lines.append(f"{fmt(start)} --> {fmt(end)}")
        lines.append(text)
        lines.append("")  # пустая строка
    Path(out_path).write_text("\n".join(lines), encoding="utf-8")
    print(f"[SRT] Субтитры сохранены: {out_path}")

# -------------------
# Основная логика показа + создание SRT
# -------------------
def play_and_export(lyrics: List[str]):
    print("Запуск — текст появится сразу. Для остановки нажми Ctrl+C.\n")
    srt_entries: List[Tuple[float, float, str]] = []
    t0 = time.perf_counter()
    current_time = 0.0

    try:
        for idx, line in enumerate(lyrics, 1):
            delay = get_delay_for_line(line)
            # Показываем строку
            clear_console()
            display = center_text_for_terminal(line)
            print(display)
            # Записываем тайминги для srt: start = текущее абсолютное время относительно t0
            start = time.perf_counter() - t0
            # ждем delay + небольшую паузу для естественности (можно снять)
            wait_time = delay
            time.sleep(wait_time)
            end = time.perf_counter() - t0
            srt_entries.append((start, end, line))
            # маленькая дополнительная пауза, чтобы не казалось резким (необязательно)
            if PAUSE_AFTER_SECTION:
                time.sleep(PAUSE_AFTER_SECTION)
    except KeyboardInterrupt:
        print("\n[!] Прервано пользователем. Создаю SRT для того, что успели показать...")
    finally:
        # Сохраняем SRT (только если есть записи)
        if srt_entries:
            make_srt(srt_entries, OUTPUT_SRT)
        print("\nГотово. Можно использовать", OUTPUT_SRT, "в монтажке.")

if __name__ == "__main__":
    play_and_export(lyrics)