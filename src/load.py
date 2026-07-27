from src.config_reader import read_config
from src.logger import get_logger


logger = get_logger()


def load_data(dataframe):

    config = read_config()

    output_path = config["PATH"]["output_file"]

    dataframe.write \
        .mode("overwrite") \
        .parquet(output_path)

    logger.info("Parquet File Written Successfully")

    logger.info(f"Output Path : {output_path}")
    logger.info(f"Output Records : {dataframe.count()}")
    logger.info("Employee ETL Completed Successfully")