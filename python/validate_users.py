import pandas as pd
def validate_dataframe(df):
    required_cols={"user_id","full_name","email"}
    
    assert len(df)>0,"Validation Failed: DataFrame is empty!"
    assert required_cols.issubset(set(df.columns)),"Validation Failed: missing  required columns!"
    assert df["user_id"].isnull().sum()==0,"validation failed: null values found in user_id!"
    assert df["user_id"].is_unique,"Validation Failed: Duplicate user_id values found!"
    print("all 4 data quality checks passed")

clean_df = pd.DataFrame([
    {"user_id": 1, "full_name": "Leanne Graham", "email": "Sincere@april.biz"},
    {"user_id": 2, "full_name": "Ervin Howell", "email": "Shanna@melissa.tv"}
])
validate_dataframe(clean_df)

# dirty_df = pd.DataFrame([
#     {"user_id": 1, "full_name": "Leanne Graham", "email": "Sincere@april.biz"},
#     {"user_id": 1, "full_name": "Ervin Howell", "email": "Sincere@april.biz"}
# ])
# validate_dataframe(dirty_df)
