# -*- coding: utf-8 -*-
"""TextBoost 热键守护逻辑。"""
from __future__ import annotations

import os

from .snippets import SnippetStore, parse_modifier, vk_for_slot, SLOT_MIN, SLOT_MAX
from .win32api import paste_text, run_hotkeys, hide_console, MOD_NOREPEAT

CONFIG_PATH = os.path.join(os.path.expanduser("~"), ".textboost", "config.json")


def build_hotkey_map(store: SnippetStore):
    """根据配置生成 {hotkey_id: (mod_flags, vk)} 映射（纯逻辑，可测）。

    仅包含已启用且非空的槽位；修饰键非法时回退到 ctrl+alt。
    """
    try:
        flags = parse_modifier(store.modifier) | MOD_NOREPEAT
    except ValueError:
        flags = parse_modifier("ctrl+alt") | MOD_NOREPEAT
    mapping = {}
    for slot in range(SLOT_MIN, SLOT_MAX + 1):
        text = store.get_text(slot)
        if store.slots[slot].enabled and text.strip():
            mapping[slot] = (flags, vk_for_slot(slot))
    return mapping


def run_daemon(store: SnippetStore):
    hide_console()
    mapping = build_hotkey_map(store)
    if not mapping:
        # 没有配置任何槽位，直接返回（守护进程空转无意义）
        return

    def on_hotkey(hid):
        text = store.get_text(hid)
        if text.strip():
            paste_text(text)

    run_hotkeys(mapping, on_hotkey)
