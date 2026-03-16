import subprocess
from typing import List, Optional

from config import DBTConfig, setup_logger

logger = setup_logger(__name__)


class DBTRunner:
    def __init__(self, config: DBTConfig):
        self.config = config
        if not self.config.project_dir.exists():
            raise FileNotFoundError(f"dbt project not found: {self.config.project_dir}")
    
    def _run_command(self, command: List[str]) -> subprocess.CompletedProcess:

        full_command = ['dbt'] + command + ['--profiles-dir', '.', '--log-path', 'logs']
        
        logger.info(f"Running: {' '.join(full_command)}")
        
        result = subprocess.run(
            full_command,
            cwd=self.config.project_dir,
            capture_output=True,
            text=True
        )
        
        if result.returncode != 0:
 
            logger.error(f"dbt Error Output:\n{result.stdout}")
            logger.error(f"dbt Error Logs:\n{result.stderr}")
            raise RuntimeError(f"dbt failed: {' '.join(full_command)}")
        

        logger.info(f"dbt Output:\n{result.stdout}") 
        logger.info("✅ Command completed")
        return result
    
    def run(self, models: Optional[str] = None) -> subprocess.CompletedProcess:
        command = ['run', '--target', self.config.target]
        if models:
            command.extend(['--models', models])
        return self._run_command(command)
    
    def test(self, models: Optional[str] = None) -> subprocess.CompletedProcess:
        command = ['test', '--target', self.config.target]
        if models:
            command.extend(['--models', models])
        return self._run_command(command)