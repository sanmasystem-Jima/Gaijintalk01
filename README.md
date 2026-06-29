# NihongoAmerican 🇺🇸

日本語テキストを入力すると、アメリカ人が一生懸命日本語を喋っているような音声に変換するツールです。

## デモ

「こんにちは、霊夢です」→ `kong knee chee ha ray moo death`

## 必要なもの

### espeak-ng

**Ubuntu/Debian:**
```bash
sudo apt install espeak-ng python3-tk
```

**Windows:**
[espeak-ng Releases](https://github.com/espeak-ng/espeak-ng/releases) から `espeak-ng-X64.msi` をダウンロードしてインストール

### Pythonライブラリ

```bash
pip install fugashi unidic-lite alkana tkinterdnd2
```

## ファイル構成

```
NihongoAmerican/
├── nihongo_american.py   # メインアプリ
├── kana_editor.py        # 辞書編集ツール
├── kana_to_words_full.json  # 変換辞書（英単語→カタカナ逆引き）
└── README.md
```

## 使い方

### メインアプリ

```bash
python3 nihongo_american.py
```

1. 日本語テキストを入力
2. ボイスと速度を選択
3. **▶ 喋らせる** をクリック
4. 変換された英単語をクリックして微調整
5. **✓ 保存** で辞書に反映

### 辞書編集ツール

```bash
python3 kana_editor.py
```

カタカナを検索して変換候補を編集できます。

## 仕組み

1. MeCab（fugashi）で日本語をカタカナに変換
2. [alkana.py](https://github.com/zomysan/alkana.py) の辞書を逆引きしてカタカナ→英単語に変換
3. espeak-ng の `en-us` ボイスで英単語を読み上げ
4. espeak-ngのリンキング・フラップT・弱形処理が自動で入り、ネイティブっぽい発音になる

## ボイス一覧

女性系: f1〜f5、Alicia、Andrea、Annie、anika、aunty、belinda、grandma、linda、shelby、steph、steph2、steph3、whisperf

男性系: m1〜m8、Alex、Andy、Denis、Gene、Gene2、Mike、Storm、david、john、paul、rob、zac、grandpa

変わり種: Demonic、croak、whisper、UniRobot、AnxiousAndy

## クレジット

- 変換辞書: [alkana.py](https://github.com/zomysan/alkana.py) by zomysan
- 音声合成: [espeak-ng](https://github.com/espeak-ng/espeak-ng)
- 形態素解析: [fugashi](https://github.com/polm/fugashi) + [unidic-lite](https://github.com/polm/unidic-lite)

## ライセンス

MIT
