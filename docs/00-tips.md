【基礎知識】

このノートは、開発中に学んだ「小さな知識」をまとめるためのノート。

設計書に書くほどではないが、今後の開発でも役立つ内容を記録する。

---

# Linux

## mkdir

フォルダを作成する。

```bash
mkdir folder-name
```

### mkdir -p

途中のフォルダもまとめて作成する。

```bash
mkdir -p data/input data/output
```

---

## touch

空のファイルを作成する。

```bash
touch README.md
```

---

## mv

ファイル・フォルダを移動、または名前変更する。

```bash
mv old new
```

---

## ls

ファイルやフォルダを確認する。

```bash
ls
ls -la
ls -la data/master
```

---

## cd

フォルダを移動する。

```bash
cd
cd folder-name
cd ~/Documents/programming
```

---

## clear

画面をきれいにする。

```bash
clear
```

ショートカット

```
Ctrl + L
```

---

# VS Code

## code .

現在のフォルダをVS Codeで開く。

```bash
code .
```

---

## よく使うショートカット

|キー|内容|
|---|---|
|Ctrl + P|ファイルを開く|
|Ctrl + F|ファイル内検索|
|Ctrl + Shift + F|プロジェクト全体検索|
|Ctrl + G|指定行へ移動|
|Ctrl + Shift + K|現在行を削除|
|Ctrl + `|ターミナル表示・非表示|
|F2|変数・関数名を一括変更|

---

# Git

## git init

Gitリポジトリを初期化する。

```bash
git init
```

---

## git status

現在のGitの状態を確認する。

```bash
git status
```

---

## git branch -m main

ブランチ名を変更する。

```bash
git branch -m main
```

`-m` は **move（名前変更）** の意味。

---

# 開発環境

|用途|ツール|
|---|---|
|エディタ|VS Code|
|ノート|Obsidian|
|テスト|Jupyter Notebook|
|バージョン管理|GitHub|

### Jupyter起動

```bash
source ~/jupyter-env/bin/activate
jupyter notebook
```

---

# Ubuntu更新

```bash
sudo apt update
sudo apt upgrade
```

まとめて実行

```bash
sudo apt update && sudo apt upgrade
```

---

# ターミナル履歴

履歴削除

```bash
history -c
history -c && history -w
rm ~/.bash_history
```

---

# Pythonコーディング規約

## スペース

```python
name = "sakudai"

a + b

x * y

print("hello")

["a", "b", "c"]
```

基本ルール

- `=` の前後にスペース
- 演算子の前後にスペース
- カンマの後ろにスペース
- 関数名と `()` の間にはスペースを入れない

---

## インデント

Pythonでは

**1段 = 半角スペース4つ**

```python
if x > 0:
    print("OK")
```

さらに深くなる場合

```python
if x > 0:
    print("positive")

    if x > 10:
        print("big")
```

### インデントが必要な場所

|構文|必要？|
|---|---|
|if|〇|
|for|〇|
|while|〇|
|def|〇|
|try|〇|
|変数代入のみ|×|

---

# 覚えておくこと

Pythonでは

- `:` の後はインデント
- インデントは4スペース
- インデントがプログラムの構造になる

## Python

### 仮想環境の作成

```bash
python3 -m venv venv

### 仮想環境の有効化

```
source venv/bin/activate
```

有効になると

```
(venv)
```

が表示される。

---

### 確認

```
which python
```

現在使用しているPythonの場所を確認できる。

```
python --version
```

Pythonのバージョンを確認できる。