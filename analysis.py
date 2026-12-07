import json
from pathlib import Path
import pandas as pd
def load_history(folder):
    folder = Path(folder)

    files = sorted(folder.rglob("StreamingHistory_music*.json"))
    extended = False

    if not files:
        files = sorted(folder.rglob("Streaming_History_Audio*.json"))
        extended = True

    if not files:
        raise FileNotFoundError(f"Không tìm thấy file lịch sử nghe trong {folder}")
 
    frames = []
    for f in files:
        with open(f, encoding="utf-8") as fp:
            frames.append(pd.DataFrame(json.load(fp)))
    df = pd.concat(frames, ignore_index=True)

    if extended:
        df = df.rename(columns={
            "ts": "endTime",
            "master_metadata_album_artist_name": "artistName",
            "master_metadata_track_name": "trackName",
            "ms_played": "msPlayed",
        })
        df = df[["endTime", "artistName", "trackName", "msPlayed"]]

    return df
WEEKDAYS = ["Thứ 2", "Thứ 3", "Thứ 4", "Thứ 5", "Thứ 6", "Thứ 7", "Chủ nhật"]


def clean_history(df):
    df = df.copy()

    # 1. Đổi chữ thành thời gian (UTC), rồi chuyển sang giờ Việt Nam
    df["endTime"] = pd.to_datetime(df["endTime"], utc=True)
    df["endTime"] = df["endTime"].dt.tz_convert("Asia/Ho_Chi_Minh")

    df = df.dropna(subset=["artistName", "trackName"])
    df = df.drop_duplicates()

    df["minutes"] = df["msPlayed"] / 60000
    df["date"] = df["endTime"].dt.date
    df["hour"] = df["endTime"].dt.hour
    df["weekday"] = df["endTime"].dt.dayofweek.map(lambda i: WEEKDAYS[i])
    df["month"] = df["endTime"].dt.strftime("%Y-%m")
    df["is_short"] = df["msPlayed"] < 30000   # nghe dưới 30 giây

    df = df.sort_values("endTime").reset_index(drop=True)
    return df
def top_artists(df, n=10, by="minutes"):
    if by == "plays":
        result = df.groupby("artistName").size()
    else:
        result = df.groupby("artistName")["minutes"].sum()
    return result.sort_values(ascending=False).head(n)


def top_tracks(df, n=10):
    return (df.groupby(["trackName", "artistName"]).size()
              .sort_values(ascending=False).head(n))


def plays_by_hour(df):
    return df.groupby("hour").size().reindex(range(24), fill_value=0)


def plays_by_weekday(df):
    return df.groupby("weekday").size().reindex(WEEKDAYS, fill_value=0)


def minutes_by_month(df):
    return df.groupby("month")["minutes"].sum()


def summary(df):
    return {
        "total_plays": len(df),
        "total_hours": df["minutes"].sum() / 60,
        "unique_artists": df["artistName"].nunique(),
        "unique_tracks": df["trackName"].nunique(),
        "avg_per_day": df.groupby("date")["minutes"].sum().mean(),
    }
def filter_by_date(df, start=None, end=None):
    result = df
    if start:
        result = result[result["date"] >= pd.to_datetime(start).date()]
    if end:
        result = result[result["date"] <= pd.to_datetime(end).date()]
    return result
def sessions(df, gap_minutes=30):
    d = df.sort_values("endTime").copy()

    d["start"] = d["endTime"] - pd.to_timedelta(d["msPlayed"], unit="ms")

    gap = d["start"] - d["endTime"].shift()

    new_session = gap.isna() | (gap >= pd.Timedelta(minutes=gap_minutes))
    d["session_id"] = new_session.cumsum()

    result = d.groupby("session_id").agg(
        start=("start", "min"),
        end=("endTime", "max"),
        tracks=("trackName", "size"),
        minutes=("minutes", "sum"),
    )
    return result