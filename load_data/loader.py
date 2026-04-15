import pandas as pd
from sqlalchemy import create_engine, text
import logging
from pathlib import Path

logger = logging.getLogger(__name__)


class DataLoader:
    def __init__(self, connection_string: str, schema: str = "raw"):
        self.engine = create_engine(connection_string)
        self.schema = schema

    def create_schema_if_not_exists(self) -> None:
        with self.engine.connect() as conn:
            conn.execute(text(f"CREATE SCHEMA IF NOT EXISTS {self.schema}"))
            conn.commit()
        logger.info(f"Schema '{self.schema}' siap.")

    def load_csv(self, file_path: str, table_name: str) -> None:
        path = Path(file_path)
        if not path.exists():
            raise FileNotFoundError(f"File tidak ditemukan: {file_path}")

        logger.info(f"Membaca {path.name}...")
        df = pd.read_csv(path)

        logger.info(f"Memuat {len(df):,} baris ke {self.schema}.{table_name}...")
        df.to_sql(
            name=table_name,
            con=self.engine,
            schema=self.schema,
            if_exists="replace",
            index=False,
        )
        logger.info(f"Selesai: {self.schema}.{table_name}")