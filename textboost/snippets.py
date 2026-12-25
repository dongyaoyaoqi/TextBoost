# -*- coding: utf-8 -*-
"""TextBoost 核心：槽位管理、配置持久化、快捷键映射（纯逻辑，可单测）。"""
from __future__ import annotations

import json
import os
from dataclasses import dataclass
from typing import Dict, List, Optional

SLOT_MIN = 1
SLOT_MAX = 9
MAX_TEXT_LEN = 4000
DEFAULT_MODIFIER = "ctrl+alt"

# 修饰键 -> Win32 MOD_* 组合值
MODIFIER_FLAGS = {
    "ctrl": 0x0002,
    "alt": 0x0001,
    "shift": 0x0004,
    "win": 0x0008,
}


def parse_modifier(modifier: str) -> int:
    """把 'ctrl+alt' 形式的修饰键解析为 Win32 MOD_* 组合值。非法输入抛 ValueError。"""
    if not modifier:
        raise ValueError("修饰键不能为空")
    parts = [p.strip().lower() for p in modifier.replace(" ", "").split("+") if p.strip()]
    if not parts:
        raise ValueError("修饰键不能为空")
    flags = 0
    for p in parts:
        if p not in MODIFIER_FLAGS:
            raise ValueError("不支持的修饰键：%s" % p)
        flags |= MODIFIER_FLAGS[p]
    return flags


def vk_for_slot(slot: int) -> int:
    """槽位 1~9 对应数字键的虚拟键码（'1'=0x31 ... '9'=0x39）。"""
    if not (SLOT_MIN <= slot <= SLOT_MAX):
        raise ValueError("槽位必须在 %d~%d 之间" % (SLOT_MIN, SLOT_MAX))
    return 0x30 + slot


@dataclass
class Slot:
    index: int
    text: str = ""
    enabled: bool = True


class SnippetStore:
    """管理 9 个速贴槽位 + 配置持久化。"""

    def __init__(self, config_path: Optional[str] = None):
        self.config_path = config_path
        self.modifier: str = DEFAULT_MODIFIER
        self.slots: Dict[int, Slot] = {i: Slot(index=i) for i in range(SLOT_MIN, SLOT_MAX + 1)}
        if config_path:
            self.load(config_path)

    # ---------------- 槽位读写 ----------------
    def set_text(self, slot: int, text: str) -> None:
        if not (SLOT_MIN <= slot <= SLOT_MAX):
            raise ValueError("槽位必须在 %d~%d 之间" % (SLOT_MIN, SLOT_MAX))
        if text is None:
            text = ""
        if len(text) > MAX_TEXT_LEN:
            raise ValueError("文本长度不能超过 %d 字符" % MAX_TEXT_LEN)
        self.slots[slot].text = text

    def get_text(self, slot: int) -> str:
        if slot not in self.slots:
            raise ValueError("无效槽位：%r" % (slot,))
        return self.slots[slot].text

    def set_enabled(self, slot: int, enabled: bool) -> None:
        if slot not in self.slots:
            raise ValueError("无效槽位：%r" % (slot,))
        self.slots[slot].enabled = bool(enabled)

    def clear(self, slot: int) -> None:
        self.set_text(slot, "")

    def list_slots(self) -> List[Slot]:
        return [self.slots[i] for i in range(SLOT_MIN, SLOT_MAX + 1)]

    def active_hotkeys(self) -> Dict[int, str]:
        """返回 {slot_index: text}，仅包含已启用且非空的槽位。"""
        return {s.index: s.text for s in self.slots.values()
                if s.enabled and s.text.strip()}

    # ---------------- 配置持久化 ----------------
    def to_dict(self) -> dict:
        return {
            "modifier": self.modifier,
            "slots": {str(i): {"text": self.slots[i].text, "enabled": self.slots[i].enabled}
                      for i in range(SLOT_MIN, SLOT_MAX + 1)},
        }

    def save(self, path: Optional[str] = None) -> None:
        path = path or self.config_path
        if not path:
            return
        os.makedirs(os.path.dirname(path) or ".", exist_ok=True)
        tmp = path + ".tmp"
        with open(tmp, "w", encoding="utf-8") as f:
            json.dump(self.to_dict(), f, ensure_ascii=False, indent=2)
        os.replace(tmp, path)

    def load(self, path: str) -> None:
        try:
            with open(path, "r", encoding="utf-8") as f:
                data = json.load(f)
        except (OSError, ValueError):
            return
        if not isinstance(data, dict):
            return
        self.modifier = data.get("modifier", DEFAULT_MODIFIER)
        slots = data.get("slots") or {}
        for i in range(SLOT_MIN, SLOT_MAX + 1):
            entry = slots.get(str(i)) or {}
            text = entry.get("text", "")
            if isinstance(text, str):
                self.slots[i].text = text[:MAX_TEXT_LEN]
            self.slots[i].enabled = bool(entry.get("enabled", True))
