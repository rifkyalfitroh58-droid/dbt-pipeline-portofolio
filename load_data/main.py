import logging
import sys
import os

sys.path.append(os.path.dirname(__file__))

from config import DatabaseConfig
from loader import DataLoader

logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s [%(levelname)s] %(message)s"
)

DATASETS = {
    "../data/olist_orders_dataset.csv": "orders",
    "../data/olist_customers_dataset.csv": "customers",
    "../data/olist_order_items_dataset.csv": "order_items",
}


def main() -> None:
    loader = DataLoader(
        connection_string=DatabaseConfig.get_connection_string(),
        schema="raw"
    )
    loader.create_schema_if_not_exists()

    for file_path, table_name in DATASETS.items():
        loader.load_csv(file_path, table_name)

    print("✅ Semua data berhasil dimuat ke PostgreSQL!")


if __name__ == "__main__":
    main()