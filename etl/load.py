import sqlalchemy
import yaml

def load_to_db(df, config_path):
    with open(config_path, "r") as f:
        config = yaml.safe_load(f)
    conn_str = config["database"]["connection_string"]
    engine = sqlalchemy.create_engine(conn_str)
    df.to_sql('integrated_data', engine, if_exists='replace', index=False)
    print(f"Loaded {len(df)} records into database.")

def save_to_excel(df, config_path):
    with open(config_path, "r") as f:
        config = yaml.safe_load(f)
    output_excel = config["output"]["cleaned_excel"]
    df.to_excel(output_excel, index=False)
    print(f"Saved cleaned data to {output_excel}")