import requests
import pandas as pd

API_URL = "https://jsonplaceholder.typicode.com/users"

def extract_users():
    response = requests.get(API_URL)
    response.raise_for_status()   # fails if API breaks

    data = response.json()
    df = pd.DataFrame(data)

    return df