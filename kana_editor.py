#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
カタカナ → 英単語 変換候補エディタ
辞書を読み込んで、カタカナごとの変換候補を編集・保存
"""

import tkinter as tk
from tkinter import messagebox
import json
import os
import subprocess

ESPEAK_VOICE = "en-us+m3"
# スクリプトと同じフォルダの辞書を使う
MAP_FILE = os.path.join(os.path.dirname(os.path.abspath(__file__)), "kana_to_words_full.json")

def speak(word):
    subprocess.Popen(f'espeak-ng -v {ESPEAK_VOICE} "{word}"', shell=True)

def load_map():
    with open(MAP_FILE, encoding='utf-8') as f:
        return json.load(f)

def save_map(data):
    with open(MAP_FILE, 'w', encoding='utf-8') as f:
        json.dump(data, f, ensure_ascii=False, indent=2)


class KanaEditor(tk.Tk):
    def __init__(self):
        super().__init__()
        self.title("変換候補エディタ")
        self.configure(bg="#1e1e2e")
        self.geometry("500x400")
        self.resizable(True, True)
        self.kana_map = load_map()
        self._build_ui()

    def _build_ui(self):
        # 検索行
        search_frame = tk.Frame(self, bg="#1e1e2e")
        search_frame.pack(fill="x", padx=20, pady=(16, 4))

        tk.Label(search_frame, text="カタカナ検索：", bg="#1e1e2e",
                 fg="#aaa", font=("", 11)).pack(side="left")

        self.entry_search = tk.Entry(search_frame, font=("", 14), width=10,
                                      bg="#2a2a3e", fg="white",
                                      insertbackground="white")
        self.entry_search.pack(side="left", padx=8)
        self.entry_search.bind("<Return>", lambda e: self._search())

        tk.Button(search_frame, text="検索", bg="#4a9eff", fg="white",
                  font=("", 12), relief="flat", cursor="hand2",
                  command=self._search).pack(side="left")

        # 結果表示
        tk.Label(self, text="現在の候補：", bg="#1e1e2e",
                 fg="#888", font=("", 10)).pack(anchor="w", padx=20, pady=(12, 2))

        self.lbl_current = tk.Label(self, text="", bg="#16162a", fg="#4a9eff",
                                     font=("", 14), anchor="w", padx=8, pady=6)
        self.lbl_current.pack(fill="x", padx=20)

        # 新しい候補入力
        tk.Label(self, text="新しい候補（スペース区切りで複数可）：",
                 bg="#1e1e2e", fg="#888", font=("", 10)).pack(anchor="w", padx=20, pady=(12, 2))

        edit_frame = tk.Frame(self, bg="#1e1e2e")
        edit_frame.pack(fill="x", padx=20)

        self.entry_new = tk.Entry(edit_frame, font=("", 14), width=24,
                                   bg="#2a2a3e", fg="white",
                                   insertbackground="white")
        self.entry_new.pack(side="left", padx=(0, 8))
        self.entry_new.bind("<Return>", lambda e: self._save_entry())

        tk.Button(edit_frame, text="▶ 試聴", bg="#666", fg="white",
                  font=("", 12), relief="flat", cursor="hand2",
                  command=self._preview).pack(side="left", padx=4)

        tk.Button(edit_frame, text="✓ 保存", bg="#2ecc71", fg="white",
                  font=("", 12, "bold"), relief="flat", cursor="hand2",
                  command=self._save_entry).pack(side="left", padx=4)

        # ステータス
        self.lbl_status = tk.Label(self, text=f"辞書: {len(self.kana_map)}パターン",
                                    bg="#1e1e2e", fg="#555", font=("", 9))
        self.lbl_status.pack(pady=(20, 4))

    def _search(self):
        kana = self.entry_search.get().strip()
        if not kana:
            return
        self.current_kana = kana
        if kana in self.kana_map:
            candidates = self.kana_map[kana]
            self.lbl_current.config(text=f"{kana}  →  {', '.join(candidates)}")
            self.entry_new.delete(0, tk.END)
            self.entry_new.insert(0, " ".join(candidates))
        else:
            self.lbl_current.config(text=f"{kana}  →  （辞書にありません）")
            self.entry_new.delete(0, tk.END)

    def _preview(self):
        word = self.entry_new.get().strip().split()[0]
        if word:
            speak(word)

    def _save_entry(self):
        kana = self.entry_search.get().strip()
        new_val = self.entry_new.get().strip()
        if not kana or not new_val:
            return
        candidates = new_val.split()
        self.kana_map[kana] = candidates
        save_map(self.kana_map)
        self.lbl_current.config(text=f"{kana}  →  {', '.join(candidates)}")
        self.lbl_status.config(text=f"✓ 保存しました：{kana} → {candidates}")


if __name__ == "__main__":
    app = KanaEditor()
    app.mainloop()
