import pandas as pd
from sklearn.metrics import r2_score, mean_absolute_error, root_mean_squared_error

def load_monthly_parquets(raw_path, months):
    dfs = []
    for m in months:
        df = pd.read_parquet(raw_path + f'yellow_tripdata_2023-{m}.parquet', engine='fastparquet')
        dfs.append(df)
    return pd.concat(dfs, ignore_index=True)
# Function for loading monthly parquet files and return a single concatenated DataFrame

def merge_zone_lookup(df,zone_lookup):
 pu_lookup = zone_lookup.rename(columns = {'Borough': 'PU_Borough', 'Zone':'PU_Zone', 'LocationID' : 'PU_LocationID', 'service_zone' : 'PU_service_zone'})
 do_lookup = zone_lookup.rename(columns = {'Borough': 'DO_Borough', 'Zone':'DO_Zone', 'LocationID' : 'DO_LocationID', 'service_zone' : 'DO_service_zone'})
 df = pd.merge(df,pu_lookup, how='left', left_on= 'PULocationID', right_on ='PU_LocationID')
 df = pd.merge(df,do_lookup, how='left', left_on ='DOLocationID', right_on ='DO_LocationID')
 df.drop(columns=['PU_LocationID','DO_LocationID'],inplace = True)
 return df
#Merges the two dataframes and drops the redundant location ids

def run_query(query_path,conn):
   with open(query_path) as f:
    return pd.read_sql(f.read(),conn)
 #Reading the file and returning it into a dataframe
 

def evaluate(name, y_true, y_pred):
    return {
        'model': name,
        'R2': r2_score(y_true, y_pred),
        'MAE': mean_absolute_error(y_true, y_pred),
        'RMSE': root_mean_squared_error(y_true, y_pred)
    }
#Function for appending convenience