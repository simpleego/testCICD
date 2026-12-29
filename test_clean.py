import pandas as pd

from clean import fill_distance


def make_sample():
    return pd.DataFrame({
        "지역": ["도심", "도심", "도심", "도심", "도심"],
        "거리": [1.0, 2.0, 3.0, 10.0, None],
    })


def test_빈칸이_남지_않는다():
    result = fill_distance(make_sample())
    assert result["거리"].isna().sum() == 0


def test_지역_중앙값으로_채운다():
    result = fill_distance(make_sample())
    # 1, 2, 3, 10의 중앙값 = (2 + 3) / 2 = 2.5
    assert result["거리"].iloc[4] == 2.5


def test_원본은_바뀌지_않는다():
    sample = make_sample()
    fill_distance(sample)
    assert sample["거리"].isna().sum() == 1
