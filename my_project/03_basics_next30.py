# 関数
# 問題 61 関数の定義
# 呼び出されると "Hello World" と出力する関数 sample を定義し、その関数を3回呼び出してください。

# def sample():
#     """ハローワールドを出力する関数"""
#     print('Hello Wolod')

# sample()
# sample()
# sample()

# 問題 62 関数の引数
# 引数 name を受け取り "こんにちは、{name} さん" と出力する関数 greet を定義し、引数に "テスト" を渡して実行してください。
# ただし、出力する文字列内の "{name}" は引数で受け取った文字列 name の値に置き換えてください。
# name = 'jhon'

# def greet(name):
#     "呼び出し"
#     print(f'こんにちは、{name}さん')

# greet(name)

# 問題 63 関数の戻り値
# 引数 a と b を受け取り、それらの和を返す関数 add を定義してください。
# さらに、引数に 1 と 2 を渡して実行し、結果を出力してください。

# def add(a, b):
#     """関数"""
#     return a + b

# print(add(3, 5))
# result = add(5,7)
# print(result)

# 問題 64 デフォルト引数
# デフォルト値 "ゲスト" を設定した引数 name を持ち、"ようこそ、{name} さん" と出力する関数 welcome_message を定義してください。
# 定義した関数 welcome_message を次の2通りで実行してください。

# (1) 引数を指定せずに呼び出す
# (2) 引数に "管理者" を指定して呼び出す
# def welcome_message(name='ゲスト'):
#     """テスト"""
#     print(f'ようこそ、{name}さん')

# welcome_message()
# welcome_message('テスト')

# 問題 65 可変長引数とキーワード引数
# 可変長引数 args とキーワード引数 kwargs を設定した関数 print_args を定義し、可変長引数とキーワード引数を print 関数で表示する処理を作成してください。
# また、作成した関数を用いて print_args('A', 'B', key1='X', key2='Y') を実行してください。

# def print_args(*args, **kwargs):
#     """test"""
#     print(args, kwargs)

# print_args('A', 'B', key1='X', key2='Y')

# クラス
# 問題 66 クラスの作成
# 次の条件を満たすクラス SimpleClass を定義し、引数に "サンプル" を指定してオブジェクトを初期化してください。

# (1) 初期化を行う際に1つの引数 name を受け取る
# (2) 初期化処理で "名前が {name} のオブジェクトを作成しました" と出力する

# class SimpleClass:
#     """クラス"""

#     count = 0

#     def __init__(self, name):
#         self.name = name
#         print(f'名前が{name}のオブジェクトを作成しました')
#         SimpleClass.count += 1

#     def print_name(self):
#         """test"""
#         print(self.name)

# test = SimpleClass('サンプル1')
# test = SimpleClass('サンプル2')
# test = SimpleClass('サンプル3')
# print(SimpleClass.count)

# 問題 67 メソッドの作成
# 前の問題で作成したクラス SimpleClass に次の２つの機能を追加してください。

# (1) クラス SimpleClass のオブジェクト初期化処理において、引数 name で指定された値をインスタンス変数 name で保持する。
# (2) メソッド print_name が実行されると、インスタンス変数 name の値を print 関数で出力する。

# 問題 68 クラスメソッドの作成
# 前の問題で作成したクラス SimpleClass に次の２つの機能を追加してください。

# (1) クラス SimpleClass のインスタンスが作成された回数をクラス変数 count で保持する。
# (2) クラスメソッド print_count が実行されると、クラス変数 count の値を print 関数で表示する。

# import import_test

# import_test.sample()

# 問題 70 自作ライブラリの使用
# 前問で作成したモジュール import_test を含むライブラリ library_test を作成してください。
# そのライブラリのモジュール import_test を別のモジュールからインポートし、sample 関数を呼び出してください。
# from library_test import import_test

# import_test.sample()

# マジック変数
# 問題 71 Python ファイルのパス
# マジック変数 __file__ を使用して、実行している Python ファイルのパスを表示してください。
# print(__file__)
# 問題 72
# print(__package__)

# 問題 73 実行中のモジュール
# 現在実行中の Python ファイルがメインモジュールとして直接実行されたかどうかを判定し、直接実行された場合に "直接実行" と出力してください。
# x = __name__
# print(type(x))
# print(__name__)
# if __name__ == '__main__':
#     print('直接実行')

# 標準ライブラリ
# 問題 74 標準ライブラリの使用
# import キーワードを使って標準ライブラリの datetime モジュールをインポートしてください。
# datetime モジュールの datetime クラスのクラスメソッド now を実行し、取得した現在時刻のオブジェクトを print 関数で出力してください。

# import datetime

# now1 = datetime.datetime.now()
# print(now1)

# 問題 75 from と import
# from キーワードを使って datetime モジュールから date クラスをインポートしてください。
# date クラスの today メソッドで現在日付のオブジェクトを取得し、print 関数で出力してください。
# from datetime import datetime

# today1 = datetime.today()
# print(today1)

# 問題 76 モジュールの別名インポート
# as キーワードを用いて datetime モジュールを別名 dt という名前でインポートしてください。
# datetime クラスのクラスメソッド now を実行し、取得した現在時刻のオブジェクトを print 関数で出力してください。

# import datetime as dt

# print(dt.datetime.now())

# ファイル操作
# 問題 77 ファイルの存在確認
# 標準ライブラリ pathlib モジュールから Path クラスをインポートしてください。
# カレントディレクトリに "test.txt" というファイルが存在するかどうかを判定し、結果を True または False で出力してください。

from pathlib import Path

# filepath = Path('test.txt')
# print(filepath)
# print(type(filepath))
# print(filepath.exists())

# 問題 78 ファイルへの書き込み
# 文字列 "Hello, World!" を Python でカレントディレクトリのファイル "test.txt" に書き込んでください。
# ただし、同名のファイルが存在する場合、既存のテキストデータを無視して書き込んだ値で上書きしてください。

# with open('test.txt', 'w', encoding='UTF-8') as file:
#     file.write('Hello, World2!')

# 問題 79 ファイルへの追記
# 文字列 "Hello, World!" を Python でカレントディレクトリのファイル "test.txt" に書き込んでください。
# ただし、同名のファイルが存在する場合は既存のテキストデータを保持し、末尾に追記する形で書き込んでください。
# with open('test.txt', 'a', encoding='utf-8') as file:
#     file.write('Hello, World3!')

# 問題 80 ファイルの読み取り
# カレントディレクトリにあるファイル "test.txt" の内容を読み取り、print 関数で出力してください。
# ただし、ファイルが存在しない場合は "ファイルが存在しません" と出力してください。
# try:
#     with open('test.txt', 'r', encoding='utf-8') as file:
#         # content = file.read()
#         # print(content)
#         file.seek(0)
#         print(file.read())
# except FileNotFoundError:
#     print('ファイルが存在しません')

# 問題 81 ファイルの削除
# カレントディレクトリにあるファイル "test.txt" を削除してください。
# ただし、ファイルが存在しない場合は「ファイルが存在しません」と表示してください。
# filepath = Path('test.txta')
# try:
#     filepath.unlink()
#     print('fileを削除しました。')
# except FileNotFoundError as e:
#     print('ファイルが存在しませんdesu')
#     print(e)

# 問題 82 csvのリスト型書き込み
# 標準ライブラリの csv モジュールをインポートしてください。
# 次の変数 lst の情報をカレントディレクトリのテキストファイル "test.csv" にカンマで区切られたcsv形式で書き込んでください。
import csv

# lst = [
#     [1, 2, 3],
#     [4, 5, 6],
#     [7, 8, 9],
# ]

# with open('test.csv', 'w', newline='') as file:
#     writer = csv.writer(file)
#     writer.writerows(lst)
#     writer.writerow(lst)

# 問題 83 csvのリスト型読み込み
# 標準ライブラリの csv モジュールをインポートしてください。
# カレントディレクトリのcsv形式のテキストファイル "test.csv" を読み込み、カンマ部分で分割したリストを1行ずつ出力してください。
# list = []
# with open('test.csv', 'r', newline='') as file:
#     reader = csv.reader(file)
#     print(reader)
#     for i in reader:

#         print(i)

# 問題 84 csvの辞書型書き込み
# 標準ライブラリの csv モジュールをインポートしてください。
# 次の変数 lst の情報をカレントディレクトリのテキストファイル "test.csv" にヘッダ行を持つcsv形式で書き込んでください
# lst = [
#     {'id': '0001', 'name': 'admin'},
#     {'id': '0002', 'name': 'guest'},
#     {'id': '0003', 'name': 'test'},
# ]

# with open('test.csv', 'w', newline='') as file:
# writer = csv.DictWriter(file, fieldnames=('id', 'name'))
# writer = csv.DictWriter(file, fieldnames=('id', 'name'))
# writer.writeheader()
# writer.writeheader('aaa', 'iii')# これはエラー
# print(writer.writeheader())
# writer.writerows(lst)
# writer2 = csv.writer(file)
# writer2.writerow(lst.values())# error

# 問題 85 csvの辞書型読み込み
# 標準ライブラリの csv モジュールをインポートしてください。
# カレントディレクトリのcsv形式のテキストファイル "test.csv" を読み込み、ヘッダ行をキーとする辞書を1行ずつ出力してください。

# with open('test.csv', 'r', newline='') as file:
#     reader = csv.DictReader(file)
#     print(reader)
#     for dct in reader:
#         print(dct)

# 入力と出力
# 問題 86 コマンドライン引数
# 標準ライブラリの sys モジュールをインポートしてください。
# コマンドライン引数が1つだけ指定されているか判定し、次の分岐処理を行ってください。

# (1) コマンドライン引数が1つだけ指定されている場合、そのコマンドライン引数の値を print 関数で出力してください。
# (2) 指定されているコマンドライン引数が1つではない場合、メッセージ "引数の数が不正です" を print 関数で出力してください。

import sys

# 実行コマンドはこちら
# python3 -m my_project.03_basics_next30 test
# Python では my_project.03_basics_next30 が第一引数となる
# if len(sys.argv) == 2:
#     print(len(sys.argv))
#     print(len(sys.argv[1]))
#     print(sys.argv[1], sys.argv[0])
# else:
#     print("引数の数が不正です")

# 問題 87 input
# 入力プロンプトとして "文字を入力してください" と表示してユーザが入力する値を取得し、入力された値を print 関数で表示してください

# user_input = input('文字を入力してください：')
# print('入力した文字はこちら：', user_input)

# 問題 88 pprint
# 標準ライブラリの pprint モジュールから pprint 関数をインポートしてください。
# 次の変数 lst を print 関数と pprint 関数でそれぞれ表示してください。

from pprint import pprint

# lst = [
#     {'id': '0001', 'name': 'admin'},
#     {'id': '0002', 'name': 'guest'},
#     {'id': '0003', 'name': 'test'},
# ]

# pprint(lst)
# print(lst)

# 問題 89 メッセージボックス
# 標準ライブラリの tkinter モジュールのサブモジュール messagebox から showinfo 関数と askyesno 関数をインポートしてください。
# それぞれの関数を使用して、"タイトル" と "メッセージ" 設定したメッセージウィンドウを表示してください

# from tkinter.messagebox import showinfo, askyesno
# from tkinter.messagebox
import tkinter as tk
from tkinter import messagebox

# showinfo("タイトル", "メッセージ")
# askyesno("タイトル", "メッセージ")

# ⚠️ Mac環境での仕様バグ（無限ループやフリーズ）を防ぐための、おまじないの1行
# root = tk.Tk()
# root.withdraw() # メインの空っぽの大きなウィンドウを表示させないように隠す

# print("--- 実験開始！ウィンドウを閉じると次に進みます ---")

# # 1. showinfo（情報提示：すでに試した、通常のOKボタン）
# messagebox.showinfo("showinfo", "これは通常の『情報』メッセージです。")

# # 2. showwarning（警告：アイコンが黄色い警告マークなどに変わる）
# messagebox.showwarning("showwarning", "注意してください！『警告』です。")

# # 3. showerror（エラー：アイコンが赤いバツマークなどに変わる）
# messagebox.showerror("showerror", "問題が発生しました！『エラー』です。")

# # 4. askquestion（質問：『はい』『いいえ』で答える。戻り値は 'yes' / 'no' の文字列）
# res1 = messagebox.askquestion("askquestion", "続けますか？")
# print(f"askquestionの答え: {res1} (型: {type(res1)})")

# # 5. askyesno（質問：すでに試した『はい』『いいえ』。戻り値は True / False の布分）
# res2 = messagebox.askyesno("askyesno", "本当によろしいですか？")
# print(f"askyesnoの答え: {res2} (型: {type(res2)})")

# # 6. askokcancel("質問：『OK』と『キャンセル』の2択。戻り値は True / False）
# res3 = messagebox.askokcancel("askokcancel", "インストールを開始してOKですか？")
# print(f"askokcancelの答え: {res3}")

# # 7. askretrycancel（質問：失敗した時などの『再試行』と『キャンセル』。戻り値は True / False）
# res4 = messagebox.askretrycancel("askretrycancel", "接続に失敗しました。再試行しますか？")
# print(f"askretrycancelの答え: {res4}")

# print("--- すべての実験が終了しました！ ---")

# 問題 90 ログ出力
# 標準ライブラリの logging モジュールをインポートし、下記の basicConfig を実行してください。
# ロガーオブジェクトを使用して、情報ログ「正常終了しました」と異常ログ「予期せぬエラーが発生しました」をログ出力してください。

import logging

# logging.basicConfig(
#     level=logging.INFO,
#     format='[%(asctime)s][%(levelname)-5s] %(message)s',
# )

# 回答例
# logger = logging.getLogger(__name__)
# print(__name__)
# logger.info('正常終了しました')
# logger.error('予期せぬエラーが発生しました')
