import pandas as pd
import glob
import os
import logging
from typing import List

# Setup professional logging instead of 'print' statements
logging.basicConfig(level=logging.INFO, format='%(levelname)s: %(message)s')

def get_raw_data_files(directory: str) -> List[str]:
    """Retrieves all monthly sales CSV files."""
    pattern = os.path.join(directory, "Sales_*.csv")
    return glob.glob(pattern)

def run_etl_pipeline(input_dir: str, output_path: str):
    """
    Main ETL Pipeline:
    Extract: Reads multiple monthly CSVs.
    Transform: Cleans header collisions and handles data types.
    Load: Saves a single optimized master CSV.
    """
    files = get_raw_data_files(input_dir)
    
    if not files:
        logging.error(f"No source files found in {input_dir}")
        return

    logging.info(f"Ingesting {len(files)} source files...")
    
    # Senior optimization: List comprehension for faster I/O
    df_list = [pd.read_csv(f) for f in files]
    master_df = pd.concat(df_list, ignore_index=True)

    # TRANSFORM LOGIC
    # 1. Drop complete null rows (common in real-world retail data)
    master_df.dropna(how='all', inplace=True)

    # 2. Fix header collisions (Tutorial datasets often repeat headers mid-file)
    master_df = master_df[master_df['Order Date'] != 'Order Date']

    # 3. Type Conversion (Crucial for Analysis performance)
    master_df['Quantity Ordered'] = pd.to_numeric(master_df['Quantity Ordered'], errors='coerce')
    master_df['Price Each'] = pd.to_numeric(master_df['Price Each'], errors='coerce')

    # LOAD LOGIC
    os.makedirs(os.path.dirname(output_path), exist_ok=True)
    master_df.to_csv(output_path, index=False)
    
    logging.info(f"Pipeline complete. Master dataset saved to: {output_path}")
    logging.info(f"Total records processed: {len(master_df)}")

if __name__ == "__main__":
    # Define paths relative to root
    RAW_DATA_DIR = os.path.join("data", "raw")
    PROCESSED_FILE = os.path.join("data", "processed", "master_sales.csv")
    
    run_etl_pipeline(RAW_DATA_DIR, PROCESSED_FILE)