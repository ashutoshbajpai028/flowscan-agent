import pandas as pd

def parse_events_sheet(csv_path: str) -> list:
    """
    Parses the events mapping sheet into a list of dictionaries.
    """
    try:
        df = pd.read_csv(csv_path)
        # Convert NaN to None
        df = df.where(pd.notnull(df), None)
        return df.to_dict(orient='records')
    except Exception as e:
        print(f"Error parsing {csv_path}: {e}")
        return []
