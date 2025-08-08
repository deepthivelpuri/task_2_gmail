from src.extract import extract
from src.transform import transform
from src.load import load


if __name__=='__main__':
    df=extract()
    final_df=transform(df)
    load(final_df)
