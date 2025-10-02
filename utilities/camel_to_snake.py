from pandas import DataFrame

NAME_MAP = {
    "barcode": "barcode",
    "createdAt": "created_at",
    "qrCode": "qr_code",
    "updatedAt": "updated_at"
}

def camel_to_snake(df: DataFrame) -> DataFrame:

  df = df.rename(columns=NAME_MAP, inplace=True)
  return df