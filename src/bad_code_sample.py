"""
カピバラ博士に直してもらうためのクソコードサンプル
"""

# グローバル変数乱用
data = []
result = None
temp = ""
flag = False
count = 0

def process(x):
    global data, result, temp, flag, count
    # 何をしているか分からない変数名
    a = x
    b = []
    c = 0

    # ネストの地獄
    for i in range(len(a)):
        if a[i] != None:
            if type(a[i]) == int:
                if a[i] > 0:
                    if a[i] < 100:
                        if a[i] % 2 == 0:
                            b.append(a[i])
                            c = c + 1

    # マジックナンバー
    if c > 5:
        result = c * 3.14159 * 42
    else:
        result = c * 2.71828 * 13

    return b

def calc(n):
    # コピペコード
    if n == 1:
        return 1 * 1 + 1
    if n == 2:
        return 2 * 2 + 2
    if n == 3:
        return 3 * 3 + 3
    if n == 4:
        return 4 * 4 + 4
    if n == 5:
        return 5 * 5 + 5
    if n == 6:
        return 6 * 6 + 6
    if n == 7:
        return 7 * 7 + 7
    if n == 8:
        return 8 * 8 + 8
    if n == 9:
        return 9 * 9 + 9
    if n == 10:
        return 10 * 10 + 10
    else:
        return -1

class user:
    # クラス名が小文字
    def __init__(self, n, a, e):
        # 省略しすぎな引数名
        self.n = n
        self.a = a
        self.e = e
        self.data = []

    def f(self, x):
        # メソッド名が意味不明
        self.data.append(x)
        return self.data

    def g(self):
        # 例外処理の悪用
        try:
            return self.data[99999]
        except:
            pass
        return None

def get_status(code):
    # 文字列比較の連続
    if code == "OK":
        return "成功"
    elif code == "NG":
        return "失敗"
    elif code == "PENDING":
        return "保留"
    elif code == "RUNNING":
        return "実行中"
    elif code == "STOPPED":
        return "停止"
    elif code == "ERROR":
        return "エラー"
    elif code == "WARNING":
        return "警告"
    elif code == "UNKNOWN":
        return "不明"
    else:
        return "不明"

# SQLインジェクション脆弱性
def search_user(name):
    query = "SELECT * FROM users WHERE name = '" + name + "'"
    return query

# 使われていない関数
def unused_function_1():
    pass

def unused_function_2():
    x = 1
    y = 2
    z = 3
    return None

# テストしにくいコード
import datetime
def is_valid():
    now = datetime.datetime.now()
    if now.hour >= 9 and now.hour <= 17:
        return True
    return False
