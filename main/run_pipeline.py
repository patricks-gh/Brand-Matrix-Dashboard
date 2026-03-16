# run_pipeline.py
from config import get_config, setup_logger
from extract import GoogleSheetsExtractor, DuckDBLoader
from transform.dbt_runner import DBTRunner 

logger = setup_logger(__name__)

class Pipeline:
    def __init__(self):
        self._print_header("INITIALIZATION")
        self.config = get_config()
        
        self.extractor = GoogleSheetsExtractor(self.config.google_sheets)
        self.loader = DuckDBLoader(self.config.duckdb)
        self.dbt_runner = DBTRunner(self.config.dbt)
        
        logger.info("Configuration loaded and components initialized.")
    
    def _print_header(self, title: str):
        """Helper to create clean, executive-style separators."""
        logger.info("")
        logger.info("=" * 60)
        logger.info(f"{title:^60}")
        logger.info("=" * 60)

    def extract_phase(self) -> list:
        self._print_header("PHASE 1: EXTRACTION")
        records = self.extractor.extract()
        logger.info(f"SUCCESS: Extracted {len(records)} records from Google Sheets.")
        return records
    
    def load_phase(self, records: list) -> int:
        self._print_header("PHASE 2: LOADING")
        row_count = self.loader.load_raw_data(records)
        logger.info(f"SUCCESS: Loaded {row_count} rows into DuckDB.")
        return row_count
    
    def transform_phase(self) -> None:
        self._print_header("PHASE 3: TRANSFORMATION")
        self.dbt_runner.run()
        logger.info("SUCCESS: dbt models created.")
    
    def run(self) -> None:
        try:
            records = self.extract_phase()
            
            if records:
                self.load_phase(records)
                
                logger.info("RELEASING: Closing DuckDB connection for dbt process.")
                self.loader.close()
                
                self.transform_phase()
                
                self._print_header("PIPELINE COMPLETED")
                logger.info("The Beauty Hub data pipeline has finished successfully.")
            else:
                logger.warning("SKIPPED: No records found to load.")
                
        except Exception as e:
            self._print_header("PIPELINE FAILED")
            logger.error(f"Reason: {str(e)}")
            raise e
        finally:
            self.loader.close()

if __name__ == "__main__":
    pipeline = Pipeline()
    pipeline.run()