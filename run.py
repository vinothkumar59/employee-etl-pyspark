from src.extract import extract_data
from src.transform import transform_data
from src.load import load_data
from src.utils import start_timer, stop_timer
from src.logger import get_logger

def main():

    try:

        print("=" * 60)
        print("         EMPLOYEE ETL PIPELINE")
        print("=" * 60)

        start = start_timer()

        logger = get_logger()

        dataframe = extract_data()

        print("=" * 60)
        print("INPUT DATA")
        print("=" * 60)

        dataframe.printSchema()

        dataframe.show(5, truncate=False)

        print(f"Total Records : {dataframe.count()}")

        transformed_dataframe = transform_data(dataframe)

        input_records = dataframe.count()

        output_records = transformed_dataframe.count()

        rejected_records = input_records - output_records

        print("=" * 60)
        print("VALIDATION REPORT")
        print("=" * 60)

        print(f"Input Records    : {input_records}")
        print(f"Output Records   : {output_records}")
        print(f"Rejected Records : {rejected_records}")

        print("=" * 60)
        print("TOTAL RECORDS AFTER TRANSFORMATION")
        print("=" * 60)

        print(transformed_dataframe.count())

        print("=" * 60)
        print("DEPARTMENT SUMMARY")
        print("=" * 60)

        transformed_dataframe.groupBy("department").count().show()

        print("=" * 60)
        print("SALARY BAND SUMMARY")
        print("=" * 60)

        transformed_dataframe.groupBy("salary_band").count().show()

        print("=" * 60)
        print("EXPERIENCE LEVEL SUMMARY")
        print("=" * 60)

        transformed_dataframe.groupBy("experience_level").count().show()

    
        load_data(transformed_dataframe)

        execution_time = stop_timer(start)

    
        logger.info(f"Execution Time : {execution_time} Seconds")
        

    except Exception as error:
        logger.exception(error)
        raise

    spark = transformed_dataframe.sparkSession
    spark.stop()

    print("=" * 60)
    print("Employee ETL Completed Successfully")
    print(f"Execution Time : {execution_time} Seconds")
    print("Spark Session Stopped")
    print("=" * 60)


if __name__ == "__main__":
    main()