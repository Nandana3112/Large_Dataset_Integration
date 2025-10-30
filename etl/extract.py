import pandas as pd
import yaml

def extract_data(config_path):
    with open(config_path, "r") as f:
        config = yaml.safe_load(f)
    excel_path = config["sources"]["excel"]
    csv_path = config["sources"]["csv"]
    df_excel = pd.read_excel(excel_path)
    df_csv = pd.read_csv(csv_path)
    return df_excel, df_csv