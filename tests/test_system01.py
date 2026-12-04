
# SPDX-FileCopyrightText: 2026 Yudai Tsutsumida
# SPDX-License-Identifier: BSD-3-Clause

import subprocess
from pathlib import Path

COMMAND = Path(__file__).resolve().parents[1] / "foodsuggest"


def run_command(data):
    return subprocess.run(
        [str(COMMAND)],
        input=data,
        capture_output=True,
        text=True
    )


def test_fried_rice():
    result = run_command("卵 ご飯\n")
    assert result.returncode == 0
    assert result.stdout == "チャーハン\n550\n"
    assert result.stderr == ""


def test_french_toast():
    result = run_command("卵 パン\n")
    assert result.returncode == 0
    assert result.stdout == "フレンチトースト\n400\n"


def test_carbonara():
    result = run_command("パスタ ベーコン\n")
    assert result.stdout == "カルボナーラ\n700\n"


def test_potato_soup():
    result = run_command("じゃがいも 玉ねぎ\n")
    assert result.stdout == "ポテトスープ\n250\n"


def test_oyakodon():
    result = run_command("鶏肉 玉ねぎ\n")
    assert result.stdout == "親子丼\n600\n"


def test_stir_fried_pork_and_cabbage():
    result = run_command("豚肉 キャベツ\n")
    assert result.stdout == "豚肉とキャベツの炒め物\n450\n"


def test_moon_viewing_udon():
    result = run_command("うどん 卵\n")
    assert result.stdout == "月見うどん\n420\n"


def test_miso_soup():
    result = run_command("豆腐 わかめ 味噌\n")
    assert result.stdout == "わかめ入り味噌汁\n90\n"


def test_tuna_rice_bowl():
    result = run_command("ツナ ご飯\n")
    assert result.stdout == "ツナ丼\n500\n"


def test_tomato_cheese():
    result = run_command("トマト チーズ\n")
    assert result.stdout == "トマトチーズ焼き\n220\n"


def test_unknown():
    result = run_command("りんご\n")
    assert result.returncode == 0
    assert result.stdout == "料理なし\n0\n"
    assert result.stderr == ""


def test_empty():
    result = run_command("")
    assert result.returncode != 0
    assert result.stderr != ""
