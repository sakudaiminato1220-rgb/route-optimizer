# Route Optimizer

Route Optimizer は、CSV または Excel に含まれる緯度・経度情報をもとに、
徒歩で効率よく巡回できるルートを提案するデスクトップアプリケーションです。

マンション外観撮影や現地調査など、
複数の訪問先を短時間で巡回したい業務を支援することを目的として開発しました。

出発駅を選択すると、駅からすべての訪問先を巡回し、
最後に同じ駅へ戻るルートを自動で計算します。

Version 3 では GUI を実装し、
Windows・Linux の両環境で利用できる配布可能なアプリケーションとして完成しました。



## 主な機能

- CSV・Excel ファイルの読み込み
- 全国駅マスタから最寄り駅候補を表示
- 出発駅の選択
- 徒歩巡回ルートの自動最適化
- 推定徒歩時間の計算
- 最適化結果の CSV 出力
- 最適化結果の Excel 出力
- Windows・Linux 対応 GUI
- PyInstaller による単体実行ファイル（.exe）対応



## スクリーンショット

### メイン画面
![Route Optimizer メイン画面](screenshots/main_window.png)

### 駅選択画面
![Route Optimizer 駅選択画面](screenshots/station_selection.png)

### 最適化完了画面
![Route Optimizer 最適化完了画面](screenshots/optimization_complete.png)



## 動作環境

### 開発環境

- Ubuntu 24
- Windows 11
- Python 3.12（Linux）
- Python 3.11（Windows）
- Visual Studio Code

### 動作確認済み

- Windows 11
- Ubuntu 24



## インストール・実行方法

### 開発者向け

```bash
git clone https://github.com/〇〇/route-optimizer.git

cd route-optimizer

pip install -r requirements.txt

python src/gui.py
```

### 利用者向け

配布された RouteOptimizer.exe をダブルクリックして起動してください。

Python のインストールは不要です。



## 使い方

1. RouteOptimizer を起動します。
2. CSV または Excel ファイルを選択します。
3. 表示された駅候補から出発駅を選択します。
4. 「ルート最適化」を実行します。
5. 保存先を選択し、CSV または Excel を出力します。



## アルゴリズム

Route Optimizer は以下のアルゴリズムを組み合わせて巡回ルートを生成します。

- Haversine 距離による距離計算
- 全スタート地点探索
- Nearest Neighbor 法
- 2-opt によるルート改善
- 徒歩時間の推定

Version4では、Haversine 距離を OSRM による道路距離へ変更予定です。



## プロジェクト構成

```
route-optimizer/
├── assets/          # アイコン・画像
├── data/            # 入力・出力データ
├── docs/            # 設計資料
├── screenshots/     # README用画像
├── scripts/         # 補助スクリプト
├── src/             # ソースコード
├── tests/           # テスト
├── README.md
├── requirements.txt
└── RouteOptimizer.spec
```



## 開発ロードマップ

- Version 1
  - CLI 版
  - Haversine 距離（緯度・経度から計算する直線距離）
  - Nearest Neighbor 法（現在地から最も近い未訪問地点を順番に選択）
  - 2-opt
  - CSV・Excel 出力

- Version 2
  - リファクタリング
  - GUI 設計

- Version 3
  - GUI 完成
  - Windows・Linux 対応
  - PyInstaller 対応
  - 配布可能なデスクトップアプリ化

- Version 4（予定）
  - OSRM による道路距離対応



  ## ライセンス

本プロジェクトは個人学習および業務改善を目的として開発しています。