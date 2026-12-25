# -*- coding: utf-8 -*-
"""热键映射（build_hotkey_map）测试。"""
from __future__ import annotations

import unittest

from textboost.snippets import SnippetStore
from textboost.daemon import build_hotkey_map
from textboost.win32api import MOD_NOREPEAT


class TestHotkeyMap(unittest.TestCase):
    def test_empty_store_no_hotkeys(self):
        store = SnippetStore()
        self.assertEqual(build_hotkey_map(store), {})

    def test_maps_enabled_slots(self):
        store = SnippetStore()
        store.set_text(1, "a")
        store.set_text(3, "c")
        m = build_hotkey_map(store)
        self.assertEqual(set(m.keys()), {1, 3})
        flags, vk = m[1]
        self.assertEqual(vk, 0x31)
        self.assertEqual(flags & MOD_NOREPEAT, MOD_NOREPEAT)

    def test_disabled_slot_excluded(self):
        store = SnippetStore()
        store.set_text(1, "a")
        store.set_enabled(1, False)
        self.assertEqual(build_hotkey_map(store), {})

    def test_custom_modifier_applied(self):
        store = SnippetStore()
        store.modifier = "ctrl+shift"
        store.set_text(1, "a")
        m = build_hotkey_map(store)
        flags, _ = m[1]
        self.assertEqual(flags & 0x0002, 0x0002)  # ctrl
        self.assertEqual(flags & 0x0004, 0x0004)  # shift

    def test_invalid_modifier_falls_back(self):
        store = SnippetStore()
        store.modifier = "foo+bar"
        store.set_text(1, "a")
        m = build_hotkey_map(store)
        flags, _ = m[1]
        # 回退到 ctrl+alt
        self.assertEqual(flags & 0x0002, 0x0002)
        self.assertEqual(flags & 0x0001, 0x0001)


if __name__ == "__main__":
    unittest.main()
