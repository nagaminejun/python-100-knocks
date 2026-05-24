# 問題 1 出力（基本）
# print 関数を使って "Hello, World!" を出力してください。
# print('Hello, World!')

# 問題 2 出力（複数行）
# print 関数を複数回使って、1、2、3 を順番に出力してください。
# print(1)
# print(2)
# print(3)

# 問題 3 出力（複数項目）
# print 関数を使って、数値 123 と文字列 "Hello" を一行に並べて出力してください。
# print(123, 'Hello')

# 問題 4 コメント
# 一行コメントを使って、数値 2 の出力を行わないように次のコードを変更してください。
# print(1)
# # print(2)
# print(3)

# 問題 5 複数行コメント
# 次のコードを変更し、出力を行わないコメントに修正してください。
"""
print(1)
print(2)
print(3)
"""

# 変数とデータ型
# 問題 6 変数の宣言と使用
# 変数 x に数値 10 を代入し、その値を print 関数で出力してください。
# x = 10
# print(x)

# 問題 7 数値の加算
# 数値 1 と 2 を足し算した結果を変数 x に代入し、その値を print 関数で出力してください。
# x = 1 + 2
# print(x)

# 問題 8 文字列の加算
# 文字列の "1" と "2" を結合した結果を変数 x に代入し、その値を print 関数で出力してください。
# x = "1" + "2"
# print(x)

# 問題 9 データ型の変換
# 整数 10 を文字列に変換して print 関数で出力してください。さらに、文字列 '10' を整数に変換して print 関数で出力してください。
# print(int(10))
# print(type(int('10')))

# 問題 10 エスケープシーケンス
# 改行を意味する特殊な文字列 \n を含む文字列 "1\n2\n3" をprint 関数で出力し、改行されて表示されることを確認してください。
# print('1\n2\n3')

# 問題 11 エスケープシーケンスのエスケープ
# タブ記号を意味するエスケープシーケンス \t をエスケープして、文字列 "C:\test" を表示する print 関数を実行してください。
# print('C:\\test')

# 問題 12 r文字列の使用
# r文字列と print 関数を使って "C:\test" を出力してください。
# print(r'C:\test')

# 問題 13 f文字列の使用
# 文字列変数 name に "Python" を代入し、f文字列と print 関数を使って "Hello, Python!" を出力してください
# name = 'Python'
# print(f'Hello, {name}')

# 問題 14 文字列の長さ
# 文字列 "Python" の長さ（文字数）を len 関数を使って取得し、 print 関数で出力してください。
# print(len('Python'))

# 問題 15 部分文字列
# 文字列 "Programming" の最初の3文字を取り出して出力してください。
# name = 'Programming'
# print(name[0:3])

# 問題 16 None の使用
# 変数 data に None を代入し、その値を print 関数で出力してください。
# data = 'None'
# print(data)

# 問題 17 変数のデータ型
# type 関数を使って、各データ型を出力してください。
# a = 10
# b = 3.14
# c = "Hello, Python!"
# d = True

# print(type(a))
# print(type(b))
# print(type(c))
# print(type(d))

# リスト操作
# 問題 18 リストの作成と操作
# 数値 1, 2, 3 を含むリストを作成し、2番目の要素を表示してください。
# list_a = [1, 2, 3]
# print(list_a[1])

# 問題 19 リストのスライス
# リスト [10, 20, 30, 40, 50] から [20, 30, 40] をスライスを使って取り出して出力してください。
# lst = [10, 20, 30, 40, 50]
# print(lst[1:4])

# 問題 20 リストの追加
# 変数 lst にリスト [1, 2, 3] を代入してください。
# 変数 lst の末尾に数値 4 を追加してできるリスト [1, 2, 3, 4] を print 関数で出力してください。
# lst = [1, 2,3]
# print(lst.append(4))
# print(lst)

# 問題 21 リストの長さ
# リスト [10, 20, 30] の要素数を len 関数を使って取得し、print 関数で出力してください。
# lst = [1, 2, 3]
# print(len(lst))

# 問題 22 リストの削除
# 変数 lst にリスト [1, 2, 3] を代入してください。
# 変数 lst から数値 2 を削除して、できるリスト [1, 3] を print 関数で出力してください。
# lst = [1, 2, 3]
# lst.remove(2)
# print(lst)


# 問題 23 リストの結合
# 変数 lst1 に [1, 2]、変数 lst2 に [3, 4] を代入してください。
# 2 つのリストを結合してできるリスト [1, 2, 3, 4] を print 関数で出力してください。
# lst1 = [1, 2]
# lst2 = [3, 4]
# lst = lst1 + lst2
# print(lst)

# 問題 24 条件分岐（if 文）
# 変数 x に数値 10 を代入してください。
# もし x が 5 より大きいならば、"Over 5" と表示する処理を記述してください。
# x = 10
# if x > 5:
#     print('Over')

# 問題 25 条件分岐（elif、else）
# 変数 x に数値 10 を代入してください。
# elif と else を使って変数 x の大きさを判定し、結果に応じて次のようにメッセージを出力してください。

# (1) 10 より大きい場合： "xは10より大きい"
# (2) 上記以外で 5 より大きい場合："xは5より大きいが、10以下"
# (3) 上記以外の場合： "xは5以下"
# x = 10
# if x < 10:
#     print("xは10より大きい")
# elif x > 5:
#     print("xは5より大きいが、10以下")
# else:
#     print("xは5以下")

# 問題 26 比較演算子（大小関係）
# 変数 x に数値 10、変数 y に数値 20 を代入してください。
# 次の大小関係を確認し、それぞれの結果を True か False で出力してください。

# (1) x は y より大きい
# (2) x は y 以上
# (3) x は y と等しい
# (4) x は y 以下
# (5) x は y より小さい
# x = 10
# y = 20
# print(x > y)
# print(x >= y)
# print(x == y)
# print(x <= y)
# print(x < y)

# 問題 27 比較演算子（包含関係）
# 変数 lst にリスト ["apple", "banana", "cherry"] を代入してください。
# 文字列 "apple" がリスト lst に含まれているかどうかを判定し、その結果を print 関数で出力してください。
# lst = ["apple", "banana", "cherry"]
# print('apple' in lst)

# 問題 28 比較演算子（オブジェクト）
# 変数 a にリスト [1, 2] を代入してください。
# 変数 b に変数 a を代入してください。
# 変数 a と b が同じオブジェクトであるかどうかを is 演算子で判定し、その結果を print 関数で出力してください。
# a = [1, 2]
# b = a
# print(b is a)


# 問題 29 論理演算子
# 変数 x に数値 10、変数 y に数値 20、 を代入してください。
# 論理演算子 and や or を使って次の大小関係を確認し、それぞれの結果を True か False で出力してください。

# (1) x と y の両方が 15 より大きい
# (2) x と y の少なくとも片方が 15 より大きい
# x = 10
# y = 20
# print(x > 15 and y > 15)
# print(x > 15 or y > 15)

# 問題 30 論理否定
# 変数に None を代入してください。
# is 演算子を使って、変数が None であるか判定し、None ではない場合に "x は None ではない" を出力してください。
# x = None
# if x is not None:
#     print('x は None ではない')

# 問題 31 for ループ（リスト）
# 変数にリスト [1, 2, 3] を代入してください。
# for ループを使って、リストの全ての要素を順に出力してください。
# lst = [1, 2, 3]
# for i in lst:
#     print(i)

# 問題 32 for ループ（range）
# range 関数とfor ループを使って、0 から 9 までの数を出力してください。
# for i in range(10):
#     print(i)

# 問題 33 break の使用
# 変数 x に数値 5 を代入してください。
# 0 から 9 までの数を順番に出力するfor ループ内で break を使用し、出力する値が x になった時点で処理を終了してください。
# x = 5
# for i in range(10):
#     if i == x:
#         break
#     print(i)

# 問題 34 continue の使用
# 変数 x に数値 5 を代入してください。
# 0 から 9 までの数を順番に出力するfor ループ内で continue を使用し、出力する値が x になった場合の処理をスキップしてください。
# x = 5
# for i in range(10):
#     if i == x:
#         continue
#     print(i)

# 問題 35 while ループ
# while ループを使って、10 から 1 まで 1 ずつカウントダウンして出力してください。
# x = 10
# while x >= 1:
#     print(x)
#     x -= 1

# 問題 36 タプルの作成と操作
# 変数 tpl にタプル (1, 2, 3) を代入してください。
# 変数 tpl とその先頭要素をそれぞれ print 関数で出力してください。
# tpl = (1, 2, 3)
# for t in tpl:
#     print(t)

# tpl = (1, 2, 3)
# print(tpl)
# print(tpl[0])

# ２つのタプル (1, 2) と (3, 4) を結合してできるタプル (1, 2, 3, 4) を変数 tpl に代入してください。
# 変数 tpl とその長さを print 関数で出力してください。
# tpl1 = (1, 2)
# tpl2 = (3, 4)
# tpl = tpl1 + tpl2
# print(tpl)
# print(len(tpl))

# 問題 38 集合の作成、追加、削除
# 変数 st に集合 {1, 2, 3} を代入してください。
# 変数 st のメソッドを使用して次の操作を順番に行い、それぞれの結果を print 関数で出力してください。

# (1) 変数 st に要素 1 を追加
# (2) 変数 st から要素 1 を削除
# st = {1, 2, 3}
# st.add(1)
# print(st)
# print(len(st))

# st.remove(1)
# print(st)

# st.pop()
# print(st)

# 問題 39 集合の和集合と共通部分
# 変数 x に {1, 2, 3} を代入し、変数 y に {3, 4, 5} を代入してください。
# 変数 x と変数 y の和集合 {1, 2, 3, 4, 5} を計算し、print 関数で出力してください。
# また、変数 x と変数 y の共通部分 {3} を計算し、print 関数で出力してください。

# x = {1, 2, 3}
# y = {3, 4, 5}
# st = x.union(y)
# print(st)
# st1 = x.intersection(y)
# print(st1)

# 問題 40 集合の要素
# 変数 st に集合 {1, 2, 3} を代入してください。
# for 文を用いて変数 st の要素を1つずつ出力してください。
# st = {1, 2, 3}
# for s in st:
#     print(s)

# 問題 41 辞書の作成と操作
# 変数 dct に辞書 {'id': '0001', 'name': 'guest'} を代入してください。
# 変数 dct からキー 'name' の値を取得して print 関数で出力してください。
# dct = {'id': '0001', 'name': 'guest'}
# print(dct['name'])

# 問題 42 辞書のキーと値
# 変数 dct に辞書 {'id': '0001', 'name': 'guest'} を代入してください。
# 変数 dct に含まれるキーと値の組を取得し、for 文を用いて順番に全て print 関数で出力してください。
# dct = {'id': '0001', 'name': 'guest'}
# for key, value in dct.items():
#     print(key, value)

# 問題 43 リスト内包表記
# リスト内包表記を使って、1 以上 10 未満の偶数リストを作成し、そのリストを print で表示してください。
# lst = [x for x in range(1, 10) if x % 2 == 0]
# print(lst)

# 問題 44 文字列の置換
# 変数 x に文字列 "1, 2, 3" を代入してください。
# 変数 x に含まれる文字 "," を文字 "&" に置換した文字列 "1& 2& 3" を print 関数で出力してください。
# x = ("1, 2, 3")
# print(x.replace(',', '&'))

# 問題 45 文字列の分割と結合
# 変数 x に文字列 "1, 2, 3" を代入してください。
# 変数 x を文字 "," で分割してできるリスト ['1', ' 2', ' 3'] を変数 lst に代入し、変数 lst を print 関数で出力してください。
# さらに、変数 lst 内の文字列を文字列 "&" で結合してできる文字列 "1& 2& 3" を変数 y に格納し、変数 y を print 関数で出力してください。
# x = ("1, 2, 3")
# lst = x.split(',')
# print(lst)

# y = '&'.join(lst)
# print(y)

# z = ''.join(lst)
# print(z)
# z = z.replace(' ', '')
# print(z)

# 問題 46 数値計算
# 変数 x に数値 10、変数 y に数値 3 を代入してください。
# 次の計算を行い、結果を print 関数で出力してください。

# (1) x と y を掛けた結果（積）
# (2) x を y で割った結果（小数表示）
# (3) x を y で割った整数部分
# (4) x を y で割った余り
# x, y = 10, 3
# y = 3
# print(x * y)
# print(x / y)
# print(x // y)
# print(x % y)

# 問題 47 リスト操作
# 変数 lst にリスト [1, 2, 3] を代入してください。
# 変数 lst に含まれる数値の最大値を取得し、print 関数で出力してください。
# lst = [1, 2, 3]
# print(max(lst))

# 問題 48 エラーハンドリング
# 変数 x に数値 0 を代入してください。
# 数値 1 を x で割った値を計算し、結果を print 関数で出力してください。
# ただし、try と except を使ってゼロ除算エラー ZeroDivisionError を検知し、エラーが発生した場合は "ゼロ除算エラーが発生しました" と出力してください。
# x = 0
# try:
#     print(1 / x)
# except ZeroDivisionError:
#     print('ゼロ除算エラーが発生しました')

# 問題 49 エラー処理
# 変数 x に None を代入してください。
# 変数 x の値を 2 倍した値を print 関数で出力してください。
# ただし、try と except を使って型エラー TypeError を検知し、エラーが発生した場合はエラー内容を出力してください。
# x = None
# try:
#     print(x * 2)
# except TypeError as e:
#     print(e)

# 問題 50 意図的なエラー
# 変数 x に数値 -1 を代入してください。
# 変数 x の値が負であるか判定し、負の値の場合に ValueError を発生させてください。
# このとき、エラーメッセージは "負の値が入力されました" にしてください。
# x = -1
# if x < 0:
#     raise ValueError('負の値が入力されました')

# 2.実践問題10問
# 実践問題（前半）
# 問題 51 九九の計算表示
# ２重の for 文を使って、次のような九九の計算を print 関数で出力してください。

# 1 × 1 = 1
# 1 × 2 = 2
# ...
# 1 × 9 = 9
# 2 × 1 = 2
# ...
# 2 × 9 = 18
# ...
# 9 × 1 = 9
# ...
# 9 × 8 = 72
# 9 × 9 = 81

# for i in range(1, 10):
#     for j in range(1, 10):
#         print(f'{i} × {j} = {i * j}')
#         print('{i} × {j} = {i * j}')

# 問題 52 ループと条件分岐と文字列操作
# 100 未満の正の整数の内、いずれかの桁が 3 である数を全て表示してください。
# for i in range(1, 100):
#     if '3' in str(i):
#         print(i)

# 問題 53 ループの終了条件
# 正の整数の内、いずれかの桁が 3 である数を小さいほうから100個表示してください。
# x = 1
# count = 0
# while count < 100:
#     if '3' in str(x):
#         print(x)
#         count += 1
#     x += 1

# 問題 54 2次元リストの操作
# 変数 list_2d に2次元リスト [[1, 2, 3], [4, 5, 6], [7, 8, 9]] を代入してください。
# 変数 list_2d に含まれる数値要素 1, 2,..., 9を、それぞれ 2 倍して順番に表示してください。
# list_2d = [[1, 2, 3], [4, 5, 6], [7, 8, 9]]
# for i in list_2d:
#     for j in i:
#         print(j * 2)

# 問題 55 2次元リストの作成
# リスト内包表記を用いて次のような要素を持つ 10×10 の2次元リストを作成し、print 関数で出力してください。

# ['0-0', '0-1', '0-2', '0-3', '0-4', '0-5', '0-6', '0-7', '0-8', '0-9']
# ['1-0', '1-1', '1-2', '1-3', '1-4', '1-5', '1-6', '1-7', '1-8', '1-9']
# ['2-0', '2-1', '2-2', '2-3', '2-4', '2-5', '2-6', '2-7', '2-8', '2-9']
# ['3-0', '3-1', '3-2', '3-3', '3-4', '3-5', '3-6', '3-7', '3-8', '3-9']
# ['4-0', '4-1', '4-2', '4-3', '4-4', '4-5', '4-6', '4-7', '4-8', '4-9']
# ['5-0', '5-1', '5-2', '5-3', '5-4', '5-5', '5-6', '5-7', '5-8', '5-9']
# ['6-0', '6-1', '6-2', '6-3', '6-4', '6-5', '6-6', '6-7', '6-8', '6-9']
# ['7-0', '7-1', '7-2', '7-3', '7-4', '7-5', '7-6', '7-7', '7-8', '7-9']
# ['8-0', '8-1', '8-2', '8-3', '8-4', '8-5', '8-6', '8-7', '8-8', '8-9']
# ['9-0', '9-1', '9-2', '9-3', '9-4', '9-5', '9-6', '9-7', '9-8', '9-9']

# 私の回答
# lst = [f'{x}-{y}' for x in range(10) y for y in range(10)]
# lst = [[f'{x}-{y}' for y in range(10)] for x in range(10)]
# print(lst)

# # 回答
# list_2d = [[f'{x}-{y}' for y in range(10)] for x in range(10)]
# print(list_2d)

# 問題 56 辞書の操作
# 変数 ascii_dict に辞書 {'0x30': '0', '0x40': '@', '0x50': 'P'} を代入してください。
# 変数 ascii_dict のキーと値を逆にした辞書 {'0': '0x30', '@': '0x40', 'P': '0x50'} を作成し、print 関数で出力してください。
# ascii_dict = {'0x30': '0', '0x40': '@', '0x50': 'P'}
# reversed_dict = {}
# reversed_dict = {value: key for key, value in ascii_dict.items()}
# デバック用
# for key, value in ascii_dict.items():
#     reversed_dict[value] = key
# print(reversed_dict)
# test = {}
# test['keyy'] = 'valuee'
# print(test)
# test2 = ['aaa']
# test2[0] = 'test'
# print(test2)

# 問題 57 文字列のカウント
# 変数 target_text に文字列 "hello" を代入してください。
# 変数 target_text に含まれる各文字の出現回数をカウントし、文字と出現回数の組を全て表示してください。
# target_text = 'hello'
# count_dict = {}
# for char in target_text:
#     print(char)

# for char in target_text:
#     if char in count_dict:
#         count_dict[char] += 1
#     else:
#         count_dict[char] = 1
#     print(count_dict)

# 問題 58 リストと文字列
# 変数 target_list にリスト [1, 2, 3, None, 5, None, 7] を代入してください。
# 変数 target_list の None でない要素を抽出し、文字列 "&" で結合した文字列 "1&2&3&5&7" を出力してください。
# target_list = [1, 2, 3, None, 5, None, 7]
# filtered_list = [str(item) for item in target_list if item is not None]
# print(filtered_list)
# result = '&'.join(filtered_list)
# print(result)
# filtered_list = []
# for i in target_list:
#     if i is not None:
#         filtered_list.append(str(i))
# print(filtered_list)
# '&'.join(filtered_list)
# result = '&'.join(filtered_list)
# print(result)
# filtered_list.join(0)
# test = ['a', 'b', 'c']
# ['a', 'b'].join('&')

# 問題 59 繰り返しとエラー処理
# 変数 lst にリスト [1, 2 , 3, None, 5] を代入してください。
# 変数 lst の要素を for 文で順番に取得し、要素の値をそれぞれ 2 倍して print 関数で出力してください。
# ただし、try と except を使って型エラー TypeError を検知し、エラーが発生した場合はエラー内容を出力してください。
# lst = [1, 2 , 3, None, 5]
# for i in lst:
#     try:
#         print(i * 2)
#         # print(i *= 2) # これはエラー
#     except TypeError as e:
#         print(e)

# 問題 60 辞書のリスト
# 次のリスト型の変数 employees から情報を取得し、location_id が "L01" または "L02" に一致するデータの id と name を全て表示してください。

# employees = [
#     {'id': '0001', 'name': '田中', 'location_id': 'L01'},
#     {'id': '0002', 'name': '山田', 'location_id': 'L02'},
#     {'id': '0003', 'name': '小林', 'location_id': 'L01'},
#     {'id': '0004', 'name': '藤本', 'location_id': 'L03'},
#     {'id': '0005', 'name': '佐々木', 'location_id': 'L02'},
#     {'id': '0006', 'name': '松田', 'location_id': 'L04'},
#     {'id': '0007', 'name': '中村', 'location_id': 'L01'},
#     {'id': '0008', 'name': '石川', 'location_id': 'L03'},
#     {'id': '0009', 'name': '清水', 'location_id': 'L05'},
#     {'id': '0010', 'name': '近藤', 'location_id': 'L02'}
# ]

# for employee in employees:
#     # if employee['location_id'] in {'L01', 'L02'}:
#     if employee['location_id'] in ('L01', 'L02'):
#         print(employee['id'], employee['name'])

