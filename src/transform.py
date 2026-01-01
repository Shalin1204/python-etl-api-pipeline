def transform_users(df):
    # Keep only required columns
    df = df[["id", "name", "email", "username"]].copy()

    # Standardize email
    df["email"] = df["email"].str.lower()

    return df
