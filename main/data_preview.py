import duckdb
from config.settings import THE_BEAUTY_HUB_DB_PATH

con = duckdb.connect(database=str(THE_BEAUTY_HUB_DB_PATH), read_only=False)

print("\n DUCKDB TABLE PREVIEW")
con.sql("select * from stg_product_list").show()