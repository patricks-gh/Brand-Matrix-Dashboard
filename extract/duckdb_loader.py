import duckdb
from typing import List, Dict, Any, Optional
import re
import pandas as pd
from config import DuckDBConfig, setup_logger
from datetime import datetime

logger = setup_logger(__name__)

def to_snake_case(name: str) -> str:
    name = re.sub(r'[^a-zA-Z0-9\s]', '', name)
    return name.lower().replace(' ', '_').strip('_')

class DuckDBLoader:
    def __init__(self, config: DuckDBConfig):
        self.config = config
        self.connection: Optional[duckdb.DuckDBPyConnection] = None
        self.config.db_path.parent.mkdir(parents=True, exist_ok=True)
    
    def connect(self) -> duckdb.DuckDBPyConnection:
        if not self.connection:
            logger.info(f'Connecting: {self.config.db_path}')
            self.connection = duckdb.connect(str(self.config.db_path))
            logger.info('✅ Connected')
        return self.connection

    def export_column_audit(self, df: pd.DataFrame):
        audit_path = self.config.db_path.parent / 'available_columns.txt'
        column_list = [f'    - {col}' for col in df.columns]

        with open(audit_path, 'w') as f:
            f.write('vars:\n')
            f.write('  approved_columns:\n')
            f.write('    - loaded_at\n')
            f.write('    \n'.join(column_list))
        
        logger.info(f'Exported column audit to {audit_path}')

    def load_raw_data(
        self,
        records: List[Dict[str, Any]],
        table_name: Optional[str] = None,
        replace: bool = True
    ) -> int:
        
        table_name = table_name or self.config.raw_table_name
        df = pd.DataFrame(records) 
        df['Loaded At'] = datetime.utcnow().strftime('%Y-%m-%d %H:%M:%S')
        df.columns = [to_snake_case(col) for col in df.columns]
        self.export_column_audit(df)

        logger.info(f'Loading {len(records)} records with {len(df.columns)} columns into {table_name}')

        con = self.connect()
        if replace:
            con.execute(f'DROP TABLE IF EXISTS {table_name}')


        con.execute(f'CREATE TABLE {table_name} AS SELECT * FROM df')
        
        row_count = con.execute(f'SELECT COUNT(*) FROM {table_name}').fetchone()[0]
        return row_count
    
    def close(self):
        if self.connection:
            logger.info('Closing connection')
            self.connection.close()
            self.connection = None