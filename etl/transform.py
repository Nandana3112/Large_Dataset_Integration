import pandas as pd

def clean_dataframe(df):
    #Standardize column names
    df.columns = [c.lower() for c in df.columns]

    #Strip whitespace and special characters from email
    if 'email' in df.columns:
        df['email'] = (
        df['email']
        .astype(str)
        .str.replace('\r', '', regex=True)
        .str.replace('\n', '', regex=True)
        .str.replace('_x000d_', '', regex=False)
        .str.strip()
        )   

    #Drop rows with missing emails
    df = df.dropna(subset=['email'])

    #Remove duplicates
    df = df.drop_duplicates(subset=['email'])

    #Fill missing ages with median
    if 'age' in df.columns:
        df['age'] = df['age'].fillna(df['age'].median())
    return df

def transform_data(df_excel, df_csv):
    df_excel['source'] = 'excel'
    df_csv['source'] = 'csv'
    df_all = pd.concat([df_excel, df_csv], ignore_index=True)
    df_clean = clean_dataframe(df_all)
    return df_clean