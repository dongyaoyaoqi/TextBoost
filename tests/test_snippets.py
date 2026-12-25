# -*- coding: utf-8 -*-
"""SnippetStore / 快捷键映射核心逻辑测试。"""
from __future__ import annotations

import os
import tempfile
import unittest

from textboost.snippets import (
    SnippetStore, parse_modifier, vk_for_slot, MAX_TEXT_LEN,
    SLOT_MIN, SLOT_MAX, DEFAULT_MODIFIER,
)


class TestModifier(unittest.TestCase):
    def test_parse_ctrl_alt(self):
        self.assertEqual(parse_modifier("ctrl+alt"), 0x0002 | 0x0001)

    def test_parse_single(self):
        self.assertEqual(parse_modifier("ctrl"), 0x0002)
        self.assertEqual(parse_modifier("shift"), 0x0004)

    def test_parse_all(self):
        self.assertEqual(parse_modifier("ctrl+alt+shift+win"), 0x0002 | 0x0001 | 0x0004 | 0x0008)

    def test_parse_case_and_space(self):
        self.assertEqual(parse_modifier(" Ctrl + Alt "), 0x0002 | 0x0001)

    def test_parse_invalid(self):
        with self.assertRaises(ValueError):
            parse_modifier("ctrl+foo")

    def test_parse_empty(self):
        with self.assertRaises(ValueError):
            parse_modifier("")


class TestVk(unittest.TestCase):
    def test_vk_for_slots(self):
        self.assertEqual(vk_for_slot(1), 0x31)
        self.assertEqual(vk_for_slot(9), 0x39)

    def test_vk_out_of_range(self):
        for bad in (0, 10, -1):
            with self.assertRaises(ValueError):
                vk_for_slot(bad)


class TestSlots(unittest.TestCase):
    def setUp(self):
        self.store = SnippetStore()

    def test_default_slots(self):
        self.assertEqual(len(self.store.list_slots()), SLOT_MAX)
        self.assertEqual(self.store.get_text(1), "")
        self.assertTrue(self.store.slots[1].enabled)

    def test_set_get_text(self):
        self.store.set_text(1, "hello@example.com")
        self.assertEqual(self.store.get_text(1), "hello@example.com")

    def test_set_text_none_becomes_empty(self):
        self.store.set_text(2, None)
        self.assertEqual(self.store.get_text(2), "")

    def test_set_text_out_of_range(self):
        with self.assertRaises(ValueError):
            self.store.set_text(0, "x")

    def test_set_text_too_long(self):
        with self.assertRaises(ValueError):
            self.store.set_text(1, "x" * (MAX_TEXT_LEN + 1))

    def test_get_text_invalid_slot(self):
        with self.assertRaises(ValueError):
            self.store.get_text(99)

    def test_clear(self):
        self.store.set_text(1, "abc")
        self.store.clear(1)
        self.assertEqual(self.store.get_text(1), "")

    def test_active_hotkeys_only_enabled_and_nonempty(self):
        self.store.set_text(1, "a")
        self.store.set_text(2, "")           # 空
        self.store.set_text(3, "c")
        self.store.set_enabled(3, False)     # 禁用
        self.store.set_text(4, "  ")         # 仅空白
        active = self.store.active_hotkeys()
        self.assertEqual(list(active.keys()), [1])


class TestPersistence(unittest.TestCase):
    def test_save_load_round_trip(self):
        with tempfile.TemporaryDirectory() as d:
            path = os.path.join(d, "sub", "config.json")
            store = SnippetStore()
            store.set_text(1, "我的签名")
            store.set_enabled(2, False)
            store.modifier = "ctrl+shift"
            store.save(path)
            self.assertTrue(os.path.exists(path))

            store2 = SnippetStore(path)
            self.assertEqual(store2.get_text(1), "我的签名")
            self.assertFalse(store2.slots[2].enabled)
            self.assertEqual(store2.modifier, "ctrl+shift")

    def test_load_missing_file_uses_default(self):
        with tempfile.TemporaryDirectory() as d:
            store = SnippetStore(os.path.join(d, "nope.json"))
            self.assertEqual(store.modifier, DEFAULT_MODIFIER)
            self.assertEqual(store.get_text(1), "")

    def test_load_corrupted_file_uses_default(self):
        with tempfile.TemporaryDirectory() as d:
            p = os.path.join(d, "config.json")
            with open(p, "w", encoding="utf-8") as f:
                f.write("{bad json")
            store = SnippetStore(p)
            self.assertEqual(store.get_text(1), "")


if __name__ == "__main__":
    unittest.main()
