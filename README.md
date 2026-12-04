
# foodsuggest

材料を入力すると、おすすめの料理と推定カロリーを表示するコマンドです。

## 必要なソフトウェア

- Python 3.12
- pytest（テストを実行する場合）

## 動作環境

- OS: Ubuntu 24.04 LTS
- Python: 3.12

## ダウンロード

```bash
$ git clone https://github.com/s25c1068bb-art/system01.git
$ cd system01
```

## 使用方法

標準入力から材料をスペース区切りで入力します。

```bash
$ echo "卵 ご飯" | ./foodsuggest
```

## 実行例

| 入力材料 | おすすめ料理 | 推定カロリー |
|---|---|---:|
| 卵 ご飯 | チャーハン | 550 kcal |
| 卵 パン | フレンチトースト | 400 kcal |
| パスタ ベーコン | カルボナーラ | 700 kcal |
| じゃがいも 玉ねぎ | ポテトスープ | 250 kcal |
| 鶏肉 玉ねぎ | 親子丼 | 600 kcal |
| 豚肉 キャベツ | 豚肉とキャベツの炒め物 | 450 kcal |
| うどん 卵 | 月見うどん | 420 kcal |
| 豆腐 わかめ 味噌 | わかめ入り味噌汁 | 90 kcal |
| ツナ ご飯 | ツナ丼 | 500 kcal |
| トマト チーズ | トマトチーズ焼き | 220 kcal |

※ カロリーは推定値です。
※ 出力は1行目が料理名、2行目が推定カロリーです。

## テスト方法

リポジトリのルートディレクトリで以下を実行します。

```bash
$ python3 -m pip install pytest
$ python3 -m pytest -v tests/test_system01.py
```

すべてのテストが成功すると、`12 passed` と表示されます。

## 権利関係

- 著作権: Copyright (c) 2026 Yudai Tsutsumida
- ライセンス: BSD 3-Clause License
- 使用言語: Python 3

本ソフトウェアはBSD 3-Clause Licenseの下で公開しています。詳細はLICENSEを確認してください。
