【ディレクトリ整理】
# Route Optimizer - Directory Design

## ディレクトリ構成

```
route-optimizer/
│
├── data/
│   ├── input/
│   ├── output/
│   └── master/
│       └── stations.csv
│
├── docs/
│
├── src/
│
├── tests/
│
├── README.md
├── requirements.txt
└── .gitignore
```

---

## ディレクトリの役割

### data/

プログラムで扱うデータを保存する。

#### input/

ユーザーがアップロードするCSVを保存する。

例

- spots.csv

---

#### output/

ルート計算後のCSVを出力する。

例

- route_result.csv

---

#### master/

アプリ内部で使用するマスターデータを保存する。

ユーザーが編集することは想定しない。

例

- 全国駅データ（stations.csv）

---

### src/

プログラム本体を管理する。

機能ごとにファイルを分割し、保守しやすい構成を目指す。

---

### docs/

設計書や仕様書を保存する。

開発理由や設計方針を記録し、
将来見返しても理解できる状態を維持する。

---

### tests/

テストコードを保存する。

各機能が正しく動作するかを確認するために使用する。

---

## 設計方針

このプロジェクトでは、

- コード
- データ
- 設計書

を明確に分離する。

役割ごとにフォルダを分けることで、

- 可読性
- 保守性
- 拡張性

を高めることを目的とする。

---

## 今後追加予定

src/

- main.py
- csv_loader.py
- distance.py
- station_search.py
- route_optimizer.py
- csv_writer.py

docs/

- 03-data-design
- 04-algorithm-design
- 05-development-log
- 06-errors
- 07-ideas
- 08-future-tasks
