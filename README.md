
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

### 卵とご飯の場合

```text
チャーハン
550
```

### 卵とパンの場合

```text
フレンチトースト
400
```

### パスタとベーコンの場合

```text
カルボナーラ
700
```

### じゃがいもと玉ねぎの場合

```text
ポテトスープ
250
```

### 鶏肉と玉ねぎの場合

```text
親子丼
600
```

### 該当する料理がない場合

```text
料理なし
0
```

※ カロリーは推定値です。出力は1行目が料理名、2行目が推定カロリーです。

## テスト方法

リポジトリのルートディレクトリで以下を実行します。

```bash
$ python3 -m pip install pytest
$ python3 -m pytest -v tests/test_system01.py
```

すべてのテストが成功すると、`7 passed` と表示されます。

## 権利関係

- 著作権: Copyright (c) 2026 Yudai Tsutsumida
- ライセンス: BSD 3-Clause License
- 使用言語: Python 3

本ソフトウェアはBSD 3-Clause Licenseの下で公開しています。詳細はLICENSEを確認してください。
