# -*- coding: utf-8 -*-
"""TextBoost 配置面板（tkinter）。"""
from __future__ import annotations

import tkinter as tk
from tkinter import messagebox

from textboost.snippets import SnippetStore, SLOT_MIN, SLOT_MAX

BG = "#181C24"
BG2 = "#212634"
FG = "#E8EDF4"
MUTED = "#8A93A6"
ACCENT = "#4C8DFF"
MODIFIER_CHOICES = ["ctrl+alt", "ctrl+shift", "alt+shift", "ctrl+alt+shift"]


def run_config_ui(config_path):
    store = SnippetStore(config_path)
    root = tk.Tk()
    root.title("TextBoost 配置")
    root.config(bg=BG)
    root.resizable(False, False)

    tk.Label(root, text="TextBoost 文本速贴 · 配置", bg=BG, fg=FG,
             font=("Microsoft YaHei UI", 13, "bold")).pack(pady=(14, 4))
    tk.Label(root, text="为每个槽位填写常用文本，按对应快捷键即可粘贴到任意应用",
             bg=BG, fg=MUTED, font=("Microsoft YaHei UI", 9)).pack(pady=(0, 10))

    top = tk.Frame(root, bg=BG)
    top.pack(fill="x", padx=16)
    tk.Label(top, text="修饰键：", bg=BG, fg=FG, font=("Microsoft YaHei UI", 10)).pack(side="left")
    mod_var = tk.StringVar(value=store.modifier)
    mod_menu = tk.OptionMenu(top, mod_var, *MODIFIER_CHOICES)
    mod_menu.config(bg=BG2, fg=FG, activebackground=BG2, activeforeground=FG,
                    relief="flat", highlightthickness=0)
    mod_menu["menu"].config(bg=BG2, fg=FG)
    mod_menu.pack(side="left", padx=6)

    body = tk.Frame(root, bg=BG)
    body.pack(fill="both", expand=True, padx=16, pady=10)
    entries = {}
    enabled_vars = {}
    for i in range(SLOT_MIN, SLOT_MAX + 1):
        row = tk.Frame(body, bg=BG)
        row.pack(fill="x", pady=3)
        tk.Label(row, text=str(i), width=2, bg=BG, fg=ACCENT,
                 font=("Segoe UI", 11, "bold")).pack(side="left")
        var = tk.BooleanVar(value=store.slots[i].enabled)
        enabled_vars[i] = var
        tk.Checkbutton(row, variable=var, bg=BG, activebackground=BG,
                       selectcolor=BG2).pack(side="left", padx=(2, 6))
        ent = tk.Text(row, height=2, width=46, bg=BG2, fg=FG, insertbackground=FG,
                      relief="flat", font=("Microsoft YaHei UI", 9), wrap="word")
        ent.insert("1.0", store.slots[i].text)
        ent.pack(side="left", fill="x", expand=True)
        entries[i] = ent

    def on_save():
        try:
            store.modifier = mod_var.get()
            for i in range(SLOT_MIN, SLOT_MAX + 1):
                store.set_text(i, entries[i].get("1.0", "end-1c"))
                store.set_enabled(i, enabled_vars[i].get())
            store.save(config_path)
            messagebox.showinfo("已保存", "配置已保存。\n如守护进程已在运行，请重启以生效。")
        except Exception as ex:
            messagebox.showerror("保存失败", str(ex))

    tk.Button(root, text="保存配置", command=on_save, bg=ACCENT, fg="#FFFFFF",
              activebackground=ACCENT, relief="flat", font=("Microsoft YaHei UI", 10),
              padx=20, pady=6, cursor="hand2").pack(pady=(4, 14))
    root.mainloop()
