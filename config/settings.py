from pydantic import Field
from pydantic_settings import BaseSettings, SettingsConfigDict
import os
from pathlib import Path

PROJECT_ROOT = Path(__file__).resolve().parent.parent

def find_env_file() -> Path:
    path_1 = PROJECT_ROOT.parent / 'keys' / '.env'
    path_2 = PROJECT_ROOT.parent.parent / 'keys' / '.env'

    if path_1.exists():
        return path_1
    if path_2.exists():
        return path_2
    
    return path_1

ENV_PATH = find_env_file()

class GoogleSheetsConfig(BaseSettings):
    credentials_path: Path = Field(...)
    sheet_url: str = Field(...)
    tab_name: str = Field(default='Sheet1')

    model_config = SettingsConfigDict(
        env_prefix = 'TBH_',
        env_file = ENV_PATH,
        extra='ignore'
    )

class DuckDBConfig(BaseSettings):
    db_path: Path = Field(default=Path('data/brand_matrix.duckdb'))
    raw_table_name: str = Field(default='raw_data')

    model_config = SettingsConfigDict(
        env_prefix = 'DUCKDB_',
        env_file = ENV_PATH,
        extra='ignore'
    )

class DBTConfig(BaseSettings):
    project_dir: Path = Field(default=PROJECT_ROOT / 'dbt_project')
    target: str = Field(default='dev')

    model_config = SettingsConfigDict(
        env_prefix = 'DBT_',
        env_file = ENV_PATH,
        extra='ignore'
    )

class PipelineConfig(BaseSettings):
    google_sheets: GoogleSheetsConfig = Field(default_factory=GoogleSheetsConfig)
    duckdb: DuckDBConfig = Field(default_factory=DuckDBConfig) 
    dbt: DBTConfig = Field(default_factory=DBTConfig)          
    log_level: str = Field(default='INFO')

def get_config() -> PipelineConfig:
    return PipelineConfig()

DATA_PATH = PROJECT_ROOT / 'data'
THE_BEAUTY_HUB_DB_PATH = DATA_PATH / 'the_beauty_hub.duckdb'