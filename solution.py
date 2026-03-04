import pandas
import re


def add_virtual_column(df: pandas.DataFrame, role: str, new_column: str) -> pandas.DataFrame:
    try:
        if not re.match(r'^[a-zA-Z_]+$', new_column):
            return pandas.DataFrame([])
        for column in df.columns:
            if not re.match(r'^[a-zA-Z_]+$', column):
                return pandas.DataFrame([])
        if not re.match(r'^[a-zA-Z_ \+\-\*]+$', role):
            return pandas.DataFrame([])
        new_df = df.copy()
        new_df[new_column] = new_df.eval(role)
        return new_df
    except Exception:
        return pandas.DataFrame([])
