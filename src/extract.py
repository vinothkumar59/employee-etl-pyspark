from pyspark.sql import SparkSession

from src.config_reader import read_config
from src.logger import get_logger


logger = get_logger()


def create_spark_session():

    config = read_config()

    spark = (
        SparkSession.builder
        .appName(config["SPARK"]["app_name"])
        .master(config["SPARK"]["master"])
        .getOrCreate()
    )

    logger.info("Spark Session Created")

    return spark


def extract_data():

    try:

        config = read_config()

        spark = create_spark_session()

        input_file = config["PATH"]["input_file"]

        logger.info(f"Reading CSV File : {input_file}")

        dataframe = (
            spark.read
            .option("header", True)
            .option("inferSchema", True)
            .csv(input_file)
        )

        logger.info("CSV Read Successfully")

        return dataframe

    except Exception as error:

        logger.exception(error)

        raise