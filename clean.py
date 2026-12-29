import pandas as pd

def fill_distance(df: pd.DataFrame) -> pd.DataFrame:
    """비어 있는 거리를 같은 지역의 중앙값으로 채운다."""
    result = df.copy()  # 원본을 바꾸지 않도록 복사
    region_value = result.groupby("지역")["거리"].transform("median")
    result["거리"] = result["거리"].fillna(region_value)
    return result
