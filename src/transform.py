from pyspark.sql.functions import (
    col,
    current_date,
    upper,
    when
)


def transform_data(df):

    

    df = df.dropDuplicates(["employee_id"])

    df = df.filter(col("salary") > 30000)

    df = df.filter(col("experience") > 0)

    df = df.withColumn(
        "department",
        upper(col("department"))
    )

    df = df.withColumn(
        "experience_level",
        when(col("experience") < 3, "Junior")
        .when(col("experience") < 7, "Mid")
        .when(col("experience") < 12, "Senior")
        .otherwise("Lead")
    )

    df = df.withColumn(
        "salary_band",
        when(col("salary") < 50000, "Low")
        .when(col("salary") < 90000, "Medium")
        .otherwise("High")
    )

    df = df.withColumn(
        "load_date",
        current_date()
    )

    return df