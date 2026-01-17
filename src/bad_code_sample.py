"""
リファクタリング済みのクリーンなコードサンプル

修正した問題点:
1. グローバル変数の乱用 → クラスにカプセル化
2. 意味不明な変数名 → 意味のある名前に変更
3. ネストの地獄 → 早期リターンでフラット化
4. マジックナンバー → 名前付き定数に
5. コピペコード → 汎用的な関数に
6. クラス名が小文字 → PascalCaseに
7. 省略しすぎな名前 → 意味のある名前に
8. 例外処理の悪用 → 適切な例外処理に
9. 文字列比較の連続 → 辞書によるマッピングに
10. SQLインジェクション → パラメータ化クエリに
11. 使われていない関数 → 削除
12. テストしにくいコード → 依存性注入で対応
"""

from dataclasses import dataclass
from datetime import datetime
from typing import Callable, Optional


# === 定数定義（マジックナンバー対策）===
PI = 3.14159
E = 2.71828
HIGH_COUNT_THRESHOLD = 5
HIGH_COUNT_MULTIPLIER = 42
LOW_COUNT_MULTIPLIER = 13
MIN_POSITIVE_VALUE = 1
MAX_VALUE_LIMIT = 100
BUSINESS_HOUR_START = 9
BUSINESS_HOUR_END = 17


class NumberProcessor:
    """
    数値処理を行うクラス
    グローバル変数を使わず、状態をカプセル化
    """

    def __init__(self) -> None:
        self._result: float = 0.0

    @property
    def result(self) -> float:
        return self._result

    def filter_even_numbers_in_range(
        self,
        numbers: list,
        min_value: int = MIN_POSITIVE_VALUE,
        max_value: int = MAX_VALUE_LIMIT,
    ) -> list[int]:
        """
        指定範囲内の偶数をフィルタリングする

        Args:
            numbers: 処理対象のリスト
            min_value: 最小値（この値より大きい）
            max_value: 最大値（この値より小さい）

        Returns:
            条件を満たす偶数のリスト
        """
        filtered_numbers = []

        for item in numbers:
            if not self._is_valid_even_number(item, min_value, max_value):
                continue
            filtered_numbers.append(item)

        self._calculate_result(len(filtered_numbers))
        return filtered_numbers

    def _is_valid_even_number(
        self, value: object, min_value: int, max_value: int
    ) -> bool:
        """値が有効な偶数かどうかを判定（早期リターンでネスト解消）"""
        if value is None:
            return False
        if not isinstance(value, int):
            return False
        if value <= min_value or value >= max_value:
            return False
        if value % 2 != 0:
            return False
        return True

    def _calculate_result(self, count: int) -> None:
        """カウントに基づいて結果を計算"""
        if count > HIGH_COUNT_THRESHOLD:
            self._result = count * PI * HIGH_COUNT_MULTIPLIER
        else:
            self._result = count * E * LOW_COUNT_MULTIPLIER


def calculate_square_plus_self(number: int) -> int:
    """
    n^2 + n を計算する汎用関数（コピペコード解消）

    Args:
        number: 計算対象の整数

    Returns:
        number^2 + number の結果、範囲外の場合は -1
    """
    if 1 <= number <= 10:
        return number * number + number
    return -1


@dataclass
class User:
    """
    ユーザー情報を管理するクラス
    - クラス名をPascalCaseに
    - 引数名を意味のある名前に
    - dataclassで簡潔に
    """

    name: str
    age: int
    email: str

    def __post_init__(self) -> None:
        self._activity_log: list = []

    def add_activity(self, activity: str) -> list[str]:
        """アクティビティをログに追加"""
        self._activity_log.append(activity)
        return self._activity_log.copy()

    def get_latest_activity(self) -> Optional[str]:
        """
        最新のアクティビティを取得

        Returns:
            最新のアクティビティ、なければNone
        """
        if not self._activity_log:
            return None
        return self._activity_log[-1]


# ステータスコードの辞書マッピング（文字列比較の連続を解消）
STATUS_CODE_MAP: dict[str, str] = {
    "OK": "成功",
    "NG": "失敗",
    "PENDING": "保留",
    "RUNNING": "実行中",
    "STOPPED": "停止",
    "ERROR": "エラー",
    "WARNING": "警告",
    "UNKNOWN": "不明",
}

DEFAULT_STATUS = "不明"


def get_status(code: str) -> str:
    """
    ステータスコードを日本語に変換

    Args:
        code: ステータスコード文字列

    Returns:
        対応する日本語ステータス
    """
    return STATUS_CODE_MAP.get(code, DEFAULT_STATUS)


def build_search_user_query(name: str) -> tuple[str, tuple[str, ...]]:
    """
    ユーザー検索用のパラメータ化クエリを生成（SQLインジェクション対策）

    Args:
        name: 検索するユーザー名

    Returns:
        (クエリ文字列, パラメータタプル) のタプル

    使用例:
        query, params = build_search_user_query("田中")
        cursor.execute(query, params)
    """
    query = "SELECT * FROM users WHERE name = %s"
    return query, (name,)


class BusinessHoursValidator:
    """
    営業時間の検証を行うクラス（テスタビリティ向上）

    依存性注入により、現在時刻の取得方法を外部から指定可能
    """

    def __init__(
        self,
        time_provider: Callable[[], datetime] = datetime.now,
        start_hour: int = BUSINESS_HOUR_START,
        end_hour: int = BUSINESS_HOUR_END,
    ) -> None:
        self._time_provider = time_provider
        self._start_hour = start_hour
        self._end_hour = end_hour

    def is_business_hours(self) -> bool:
        """
        現在が営業時間内かどうかを判定

        Returns:
            営業時間内ならTrue
        """
        current_time = self._time_provider()
        return self._start_hour <= current_time.hour <= self._end_hour


# 後方互換性のための関数（既存コードからの移行用）
def is_valid(time_provider: Callable[[], datetime] = datetime.now) -> bool:
    """
    現在が営業時間内かどうかを判定

    Args:
        time_provider: 現在時刻を返す関数（テスト時にモック可能）

    Returns:
        営業時間内（9時-17時）ならTrue
    """
    validator = BusinessHoursValidator(time_provider=time_provider)
    return validator.is_business_hours()
