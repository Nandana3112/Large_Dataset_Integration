def validate_data(df):
    issues = {}
    issues['missing_emails'] = df['email'].isnull().sum()
    issues['duplicate_emails'] = df['email'].duplicated().sum()
    issues['missing_ages'] = df['age'].isnull().sum() if 'age' in df.columns else 0
    print("Validation Report:")
    for k, v in issues.items():
        print(f"{k}: {v}")
    return issues