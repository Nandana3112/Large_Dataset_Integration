from extract import extract_data
from transform import transform_data
from load import load_to_db, save_to_excel
from validate import validate_data
import os

CONFIG_PATH = os.path.abspath(os.path.join(os.path.dirname(__file__), '..', 'config.yaml'))

def main():
    df_excel, df_csv = extract_data(CONFIG_PATH)
    df_clean = transform_data(df_excel, df_csv)
    validate_data(df_clean)
    load_to_db(df_clean, CONFIG_PATH)
    save_to_excel(df_clean, CONFIG_PATH)

if __name__ == "__main__":
    main()