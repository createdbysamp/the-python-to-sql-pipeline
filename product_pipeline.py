from requests.exceptions import HTTPError
from pandas import DataFrame


import requests
import pandas as pd
import sqlite3
from typing import List
from pprint import pprint

from utilities import flatten_dimensions, flatten_meta, camel_to_snake

PRODUCTS_ENDPOINT = "https://dummyjson.com/productumentation"
PRODUCT_ENDPOINT = "https://dummyjson.com/products"
DB_FILE = "data/db_file_test.db"
# DB_FILE = "data/db_file_test.db"
CREATE_TABLE_SQL = "CREATE TABLE IF NOT EXISTS inventory (id INTEGER PRIMARY KEY, title TEXT NOT NULL, dimensions_width DECIMAL, dimensions_height DECIMAL, price DECIMAL);"


def extract(PRODUCT_ENDPOINT):
    """Fetches data from the API and returns the list of products (the 'products' key)."""
    # Use the requests library here
    try:
        response = requests.get(PRODUCT_ENDPOINT)
        response.raise_for_status()
        return response.json()["products"]

    except HTTPError as e:
        print(f"Error: {e.response.status_code}")
    except Exception as e:
        print(f"Exception: {e}")

    # Remember the API response contains {'products': [...], 'total': 100, ...}


def transform(product_list: List[dict]) -> DataFrame:
    """Flattens the product list and selects/cleans key fields."""

    df = pd.json_normalize(product_list, sep="_")
    # dimensions_df = pd.json_normalize(product_list, record_path="dimensions", meta="id", sep=".")
    

    print(df[["dimensions_width", "dimensions_height", "dimensions_depth"]])
    print(df["meta_barcode"])
    # dimensions_df = flatten_dimensions(product_list)
    # meta_df = flatten_meta(product_list)

    # df["tags"] = df["tags"].str.join(", ")
    # df["images"] = df["images"].str.join(", ")

    df_dropped = df.drop(["reviews", "images", "thumbnail"], axis=1)

    # df.columns = [camel_to_snake(col) for col in df.columns]
    # return dimensions_df, meta_df

    df_final = df[["id", "title", "dimensions_width", "dimensions_height", "price"]]

    return df_final
    # Use pandas.json_normalize() here


def load(dataframe):
    """Loads the final DataFrame into a SQLite database table."""
    # Use sqlite3.connect() and df.to_sql() here
    with sqlite3.connect(DB_FILE) as conn:
        cursor = conn.cursor()
        cursor.execute(CREATE_TABLE_SQL)
        print("table created!!")

    with sqlite3.connect(DB_FILE) as conn:
        dataframe.to_sql(name="inventory", con=conn, if_exists="append", index=False)
        print("data loaded!!")


def main():
    products = extract(PRODUCT_ENDPOINT)

    if products is None:
        print("Cannot print without any products.")
        return

    products_two = transform(products)

    # pprint(products)

    load(products_two)


if __name__ == "__main__":
    # Call your functions in sequence: E -> T -> L
    main()
