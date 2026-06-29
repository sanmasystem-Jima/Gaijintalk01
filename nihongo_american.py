#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
日本語 → アメリカン発音 変換ツール
日本語テキスト → カタカナ → 英単語列 → espeak
"""

import tkinter as tk
from tkinter import messagebox
import subprocess
import json
import os
import fugashi
import unidic_lite

ESPEAK_VOICE = "en-us+m3"  # デフォルト男声
# 辞書はスクリプトと同じフォルダから読む
MAP_FILE = os.path.join(os.path.dirname(os.path.abspath(__file__)), "kana_to_words_full.json")

# 辞書読み込み
try:
    with open(MAP_FILE, encoding='utf-8') as f:
        KANA_TO_WORDS = json.load(f)
except:
    KANA_TO_WORDS = {}
    print(f"辞書が見つかりません: {MAP_FILE}")

# MeCab初期化
try:
    tagger = fugashi.Tagger('-d "' + unidic_lite.DICDIR + '"')
    MECAB_OK = True
except:
    MECAB_OK = False

# 単音フォールバック辞書（辞書にない1文字カタカナ用）
SINGLE_KANA = {
    "ア": "ah", "イ": "e", "ウ": "who", "エ": "eh", "オ": "oh",
    "カ": "car", "キ": "key", "ク": "coo", "ケ": "keh", "コ": "co",
    "サ": "sa", "シ": "she", "ス": "sue", "セ": "say", "ソ": "so",
    "タ": "ta", "チ": "chi", "ツ": "two", "テ": "teh", "ト": "toe",
    "ナ": "na", "ニ": "knee", "ヌ": "nu", "ネ": "neh", "ノ": "no",
    "ハ": "ha", "ヒ": "he", "フ": "foo", "ヘ": "heh", "ホ": "ho",
    "マ": "ma", "ミ": "me", "ム": "moo", "メ": "meh", "モ": "mo",
    "ヤ": "ya", "ユ": "you", "ヨ": "yo",
    "ラ": "ra", "リ": "re", "ル": "roo", "レ": "reh", "ロ": "ro",
    "ワ": "wa", "ヲ": "wo", "ン": "un",
    "ガ": "ga", "ギ": "gee", "グ": "goo", "ゲ": "geh", "ゴ": "go",
    "ザ": "za", "ジ": "gee", "ズ": "zoo", "ゼ": "zeh", "ゾ": "zo",
    "ダ": "da", "デ": "deh", "ド": "doh",
    "バ": "ba", "ビ": "bee", "ブ": "boo", "ベ": "beh", "ボ": "bo",
    "パ": "pa", "ピ": "pee", "プ": "poo", "ペ": "peh", "ポ": "po",
    "ッ": "", "ー": "",
}

def text_to_kana(text):
    if not MECAB_OK:
        return text
    result = ""
    for word in tagger(text):
        try:
            kana = word.feature.kana
            if kana and kana != "*":
                result += kana
            else:
                result += word.surface
        except:
            result += word.surface
    return result

def kana_to_english(kana):
    result = []
    mapping = []  # [(カタカナチャンク, 英単語), ...]
    i = 0
    while i < len(kana):
        matched = False
        for length in [4, 3, 2, 1]:
            chunk = kana[i:i+length]
            if chunk in KANA_TO_WORDS:
                word = KANA_TO_WORDS[chunk][0]
                result.append(word)
                mapping.append((chunk, word))
                i += length
                matched = True
                break
        if not matched:
            ch = kana[i]
            if ch in SINGLE_KANA and SINGLE_KANA[ch]:
                word = SINGLE_KANA[ch]
                result.append(word)
                mapping.append((ch, word))
            i += 1
    return result, mapping

def save_map(data):
    with open(MAP_FILE, 'w', encoding='utf-8') as f:
        import json
        json.dump(data, f, ensure_ascii=False, indent=2)

def speak(words, voice=None, speed=175):
    text = " ".join(words)
    v = voice or ESPEAK_VOICE
    subprocess.Popen(f'espeak-ng -v {v} -s {speed} "{text}"', shell=True)


class NihongoAmerican(tk.Tk):
    def __init__(self):
        super().__init__()
        self.title("日本語 → アメリカン発音")
        self.configure(bg="#1e1e2e")
        self.geometry("640x420")
        self.resizable(True, True)
        self._build_ui()

    def _build_ui(self):
        tk.Label(self, text="日本語テキストを入力", bg="#1e1e2e",
                 fg="#aaa", font=("", 11)).pack(pady=(16, 4))

        self.txt_input = tk.Text(self, height=4, font=("", 16),
                                  bg="#2a2a3e", fg="white",
                                  insertbackground="white",
                                  relief="flat", padx=8, pady=8)
        self.txt_input.pack(fill="x", padx=20)
        self.txt_input.bind("<Return>", self._on_enter)

        # ボイス選択
        voice_frame = tk.Frame(self, bg="#1e1e2e")
        voice_frame.pack(pady=(12,4))

        tk.Label(voice_frame, text="ボイス：", bg="#1e1e2e", fg="#aaa",
                 font=("",11)).pack(side="left", padx=(0,6))

        voices = [
            ("f1","en-us+f1"),("f2","en-us+f2"),("f3","en-us+f3"),
            ("f4","en-us+f4"),("f5","en-us+f5"),
            ("Alicia","en-us+Alicia"),("Andrea","en-us+Andrea"),
            ("Annie","en-us+Annie"),("anika","en-us+anika"),
            ("aunty","en-us+aunty"),("belinda","en-us+belinda"),
            ("grandma","en-us+grandma"),("linda","en-us+linda"),
            ("shelby","en-us+shelby"),("steph","en-us+steph"),
            ("steph2","en-us+steph2"),("steph3","en-us+steph3"),
            ("whisperf","en-us+whisperf"),
            ("m1","en-us+m1"),("m2","en-us+m2"),("m3","en-us+m3"),
            ("m4","en-us+m4"),("m5","en-us+m5"),("m6","en-us+m6"),
            ("m7","en-us+m7"),("m8","en-us+m8"),
            ("Alex","en-us+Alex"),("Andy","en-us+Andy"),
            ("Denis","en-us+Denis"),("Gene","en-us+Gene"),
            ("Gene2","en-us+Gene2"),("Mike","en-us+Mike"),
            ("Storm","en-us+Storm"),("david","en-us+david"),
            ("john","en-us+john"),("paul","en-us+paul"),
            ("rob","en-us+rob"),("zac","en-us+zac"),
            ("grandpa","en-us+grandpa"),
            ("Demonic","en-us+Demonic"),("croak","en-us+croak"),
            ("whisper","en-us+whisper"),("UniRobot","en-us+UniRobot"),
            ("AnxiousAndy","en-us+AnxiousAndy"),
        ]

        # ドロップダウンで選択
        voice_labels = [v[0] for v in voices]
        voice_values = {v[0]: v[1] for v in voices}
        self.combo_var = tk.StringVar(value="m3")
        self.voice_var = tk.StringVar(value="en-us+m3")

        def on_voice_select(label):
            self.voice_var.set(voice_values[label])

        combo = tk.OptionMenu(voice_frame, self.combo_var,
                              *voice_labels, command=on_voice_select)
        combo.config(bg="#333355", fg="white", font=("",12),
                     activebackground="#4a9eff", relief="flat")
        combo["menu"].config(bg="#333355", fg="white", font=("",11))
        combo.pack(side="left", padx=4)

        tk.Label(voice_frame, text="速度：", bg="#1e1e2e", fg="#aaa",
                 font=("",11)).pack(side="left", padx=(16,4))

        self.speed_var = tk.IntVar(value=175)
        self.lbl_speed = tk.Label(voice_frame, text="175", bg="#1e1e2e",
                                   fg="white", font=("",11), width=4)
        self.lbl_speed.pack(side="left")

        def on_speed(val):
            self.lbl_speed.config(text=str(int(float(val))))

        speed_slider = tk.Scale(voice_frame, from_=80, to=350,
                                orient="horizontal", variable=self.speed_var,
                                command=on_speed,
                                bg="#1e1e2e", fg="white", troughcolor="#333355",
                                highlightthickness=0, length=160,
                                showvalue=False)
        speed_slider.pack(side="left", padx=4)

        btn_frame = tk.Frame(self, bg="#1e1e2e")
        btn_frame.pack(pady=(4,12))

        tk.Button(btn_frame, text="▶ 喋らせる", bg="#4a9eff", fg="white",
                  font=("", 14, "bold"), width=12,
                  command=self._convert_and_speak,
                  relief="flat", cursor="hand2").pack(side="left", padx=8)

        tk.Button(btn_frame, text="クリア", bg="#555", fg="white",
                  font=("", 12), width=8,
                  command=self._clear,
                  relief="flat", cursor="hand2").pack(side="left", padx=8)

        # カタカナ表示
        tk.Label(self, text="カタカナ読み：", bg="#1e1e2e",
                 fg="#888", font=("", 10)).pack(anchor="w", padx=20)
        self.lbl_kana = tk.Label(self, text="", bg="#16162a", fg="#aaa",
                                  font=("", 13), anchor="w",
                                  wraplength=580, justify="left",
                                  padx=8, pady=6)
        self.lbl_kana.pack(fill="x", padx=20, pady=(2, 8))

        # 英単語列表示（クリックで編集）
        tk.Label(self, text="英単語変換（クリックで編集）：", bg="#1e1e2e",
                 fg="#888", font=("", 10)).pack(anchor="w", padx=20)

        self.words_frame = tk.Frame(self, bg="#16162a")
        self.words_frame.pack(fill="x", padx=20, pady=(2, 4))

        # 編集パネル
        edit_frame = tk.Frame(self, bg="#1e1e2e")
        edit_frame.pack(fill="x", padx=20, pady=(0, 8))

        self.lbl_edit_kana = tk.Label(edit_frame, text="", bg="#1e1e2e",
                                       fg="#f39c12", font=("",11))
        self.lbl_edit_kana.pack(side="left", padx=(0,6))

        self.entry_edit = tk.Entry(edit_frame, font=("",14), width=12,
                                    bg="#2a2a3e", fg="white",
                                    insertbackground="white")
        self.entry_edit.pack(side="left", padx=4)

        tk.Button(edit_frame, text="▶ 試聴", bg="#666", fg="white",
                  font=("",11), relief="flat", cursor="hand2",
                  command=self._preview_edit).pack(side="left", padx=4)

        tk.Button(edit_frame, text="✓ 保存", bg="#2ecc71", fg="white",
                  font=("",11,"bold"), relief="flat", cursor="hand2",
                  command=self._save_edit).pack(side="left", padx=4)

        self.editing_kana = None
        self.editing_idx = None
        self.current_words = []
        self.current_mapping = []

        # ステータス
        mecab_s = "MeCab: ✓" if MECAB_OK else "MeCab: ✗"
        dict_s = f"辞書: {len(KANA_TO_WORDS)}パターン" if KANA_TO_WORDS else "辞書: ✗"
        tk.Label(self, text=f"{mecab_s}　{dict_s}",
                 bg="#1e1e2e", fg="#555", font=("", 9)).pack(pady=4)

    def _on_enter(self, event):
        if not event.state & 0x1:
            self._convert_and_speak()
            return "break"

    def _convert_and_speak(self):
        text = self.txt_input.get("1.0", tk.END).strip()
        if not text:
            return
        kana = text_to_kana(text)
        words, mapping = kana_to_english(kana)
        self.lbl_kana.config(text=kana)
        self.current_words = words
        self.current_mapping = mapping
        self._build_word_buttons(words)
        if words:
            speak(words, voice=self.voice_var.get(), speed=self.speed_var.get())

    def _build_word_buttons(self, words):
        for w in self.words_frame.winfo_children():
            w.destroy()
        for i, word in enumerate(words):
            btn = tk.Button(self.words_frame, text=word,
                            bg="#16162a", fg="#4a9eff",
                            font=("",13), relief="flat", cursor="hand2",
                            command=lambda idx=i, wd=word: self._click_word(idx, wd))
            btn.pack(side="left", padx=4, pady=6)

    def _click_word(self, idx, word):
        self.editing_idx = idx
        self.entry_edit.delete(0, tk.END)
        self.entry_edit.insert(0, word)
        kana_chunk = self.current_mapping[idx][0] if idx < len(self.current_mapping) else "?"
        self.editing_kana = kana_chunk
        self.lbl_edit_kana.config(text=f"{kana_chunk} →")
        speak([word], voice=self.voice_var.get(), speed=self.speed_var.get())

    def _preview_edit(self):
        word = self.entry_edit.get().strip()
        if word:
            speak([word], voice=self.voice_var.get(), speed=self.speed_var.get())

    def _save_edit(self):
        if self.editing_idx is None:
            return
        new_word = self.entry_edit.get().strip()
        if not new_word:
            return
        self.current_words[self.editing_idx] = new_word
        # 辞書に反映
        if self.editing_kana:
            KANA_TO_WORDS[self.editing_kana] = [new_word]
            self.current_mapping[self.editing_idx] = (self.editing_kana, new_word)
            save_map(KANA_TO_WORDS)
        self._build_word_buttons(self.current_words)
        self.lbl_edit_kana.config(text=f"✓ {self.editing_kana} → {new_word}")
        self.editing_idx = None

    def _clear(self):
        self.txt_input.delete("1.0", tk.END)
        self.lbl_kana.config(text="")
        for w in self.words_frame.winfo_children():
            w.destroy()
        self.entry_edit.delete(0, tk.END)
        self.lbl_edit_kana.config(text="")
        self.current_words = []


if __name__ == "__main__":
    app = NihongoAmerican()
    app.mainloop()
