import pandas as pd
from pandas import DataFrame


def flatten_dimensions(product_list: list) -> DataFrame:

    df = pd.json_normalize(product_list, sep="_")
    dimensions_df = df[["dimensions_depth", "dimensions_height", "dimensions_width", "id"]]
    return dimensions_df


## flatten the meta object into separate columns

### drop the reviews column, the images column, and the thumbnail column
