import pandas as pd
from pandas import DataFrame

from utilities.camel_to_snake import camel_to_snake


def flatten_meta(product_list: list) -> DataFrame:

    meta_df = pd.json_normalize(product_list, record_path="meta", meta="id", sep="_")
    meta_df = meta_df[["barcode", "createdAt", "qrCode", "updatedAt"]]
    
    meta_df = camel_to_snake(meta_df)

    return meta_df


## flatten the meta object into separate columns

### drop the reviews column, the images column, and the thumbnail column
