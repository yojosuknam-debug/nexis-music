"""
기간 한정 초대곡 — guests.json 을 읽어 '지금 틀 초대곡'을 고른다(streamer.py 가 앨범 사이마다 부른다).
기간 판정은 곡이 '끝나는' 시각 기준이라 until 을 넘겨 흘러나오지 않는다.
설정·파일에 문제가 있으면 초대곡만 건너뛰고 본방송은 그대로 간다.
"""
from __future__ import annotations

import datetime as dt
import json
from pathlib import Path

HERE = Path(__file__).resolve().parent
PATH = HERE / "guests.json"
DIR = HERE / "guests"
TAIL = 120            # 청취 지연·곡 길이 오차 여유(초)


def load() -> dict:
    return json.loads(PATH.read_text(encoding="utf-8")) if PATH.exists() else {}


def until_ts(g: dict) -> float:
    d = dt.datetime.fromisoformat(g["until"])
    if d.tzinfo is None:
        raise ValueError("until 에 시간대(+09:00)가 없습니다")
    return d.timestamp()


class Guests:
    def __init__(self) -> None:
        self.last_at = 0.0        # 마지막 초대곡 시작(방송 시각). 0 = 켜진 뒤 아직 없음 → 첫 순서에 바로 튼다
        self.last_id = ""

    def next(self, t: float) -> dict | None:
        """방송 시각 t 에 틀 초대곡. 차례가 아니거나 기간이 끝났으면 None."""
        conf = load()
        if t - self.last_at < float(conf.get("every_min", 90)) * 60:
            return None
        items = conf.get("items", [])
        ids = [g["id"] for g in items]
        k = ids.index(self.last_id) + 1 if self.last_id in ids else 0
        for g in items[k:] + items[:k]:
            if t + g["ms"] / 1000 + TAIL <= until_ts(g) and (DIR / g["file"]).is_file():
                self.last_at, self.last_id = t, g["id"]
                return g
        return None


def as_album(g: dict, cover_url: str) -> dict:
    """방송 화면·nowplaying.json 이 쓰는 앨범 모양으로. 앨범 줄에 아티스트와 크레딧이 보인다."""
    return {"title": f"{g['artist']} (ISRC: {g['isrc']}) · {g['credit']}", "channel": "", "station": "",
            "cover": cover_url, "page": "", "video": "", "web_only": True,
            "tracks": [{"n": 1, "title": g["title"], "ms": g["ms"], "youtube": g.get("youtube", "")}]}


def icy(g: dict) -> str:
    return f"{g['artist']} — \"{g['title']}\" (ISRC: {g['isrc']})"
