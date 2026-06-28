# Route Optimizer
A route optimization tool for efficient field surveys using CSV coordinates.
(CSVの緯度・経度をもとに、徒歩で効率よく巡回できるルートを提案するツール)

## Overview

Route Optimizerは、徒歩で複数の訪問スポットを効率よく巡回するためのルートを提案するツールです。

現在の業務では、GoogleマイマップへCSVをアップロードして現地調査を行っていますが、訪問順は手動で決める必要があります。

このツールでは、CSVに含まれる緯度・経度をもとに、最短時間に近い巡回ルートを計算し、Googleマイマップで利用できるCSVを出力することを目的としています。

---

## Features (Planned)

* CSV読み込み
* 緯度・経度から距離計算
* 最寄り駅候補の検索
* 最短巡回ルートの計算
* 巡回順付きCSVの出力

---

## Project Structure

```
route-optimizer/
├── data/               # 入力・出力データ
├── docs/               # 設計書
├── src/                # ソースコード
├── tests/              # テストコード
├── README.md
├── requirements.txt
└── .gitignore
```

---

## Development Environment

* OS : Ubuntu
* Editor : VS Code
* Language : Python 3.12
* Version Control : Git / GitHub
* Documentation : Obsidian

---

## Development Policy

このプロジェクトでは、以下の開発サイクルを採用します。

1. 要件定義
2. 設計
3. 実装
4. Gitコミット
5. 開発記録

---

## Future Improvements

* Webアプリ化
* Google Maps API対応
* より高精度なルート計算
* UI改善
