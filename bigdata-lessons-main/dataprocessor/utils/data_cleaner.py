import pandas as pd
from typing import Any


def get_shape(df: pd.DataFrame) -> dict:
    rows, cols = df.shape
    return {
        'row_count': rows,
        'column_count': cols,
        'column_names': df.columns.tolist()
    }


def get_null_info(df: pd.DataFrame) -> dict:
    null_series = df.isnull().sum()
    total_rows = len(df)

    null_counts = null_series.to_dict()
    null_percent = {col: round((count / total_rows * 100), 2) for col, count in null_counts.items()}

    return {
        'null_counts': null_counts,
        'total_nulls': int(null_series.sum()),
        'null_percent': null_percent
    }


def get_numeric_stats(df: pd.DataFrame) -> dict:
    numeric_df = df.select_dtypes(include=['number'])
    stats_dict = {}

    for col in numeric_df.columns:
        stats_dict[col] = {
            'min': round(float(numeric_df[col].min()), 2),
            'max': round(float(numeric_df[col].max()), 2),
            'mean': round(float(numeric_df[col].mean()), 2)
        }

    return {
        'stats': stats_dict,
        'numeric_columns': numeric_df.columns.tolist()
    }


def get_top_values(df: pd.DataFrame, top_n: int = 5) -> dict:
    top_values_res = {}

    for col in df.columns:
        counts = df[col].value_counts().head(top_n)
        top_values_res[col] = [
            {'value': str(val), 'count': int(cnt)}
            for val, cnt in counts.items()
        ]

    return {'top_values': top_values_res}


def clean_data(df: pd.DataFrame) -> pd.DataFrame:
    cleaned_df = df.copy()

    cleaned_df = cleaned_df.drop_duplicates()

    str_cols = cleaned_df.select_dtypes(include=['object']).columns
    for col in str_cols:
        cleaned_df[col] = cleaned_df[col].astype(str).str.strip()

    return cleaned_df