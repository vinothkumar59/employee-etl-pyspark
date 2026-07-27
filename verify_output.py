from pyspark.sql import SparkSession

spark = (
    SparkSession.builder
    .appName("Verify Output")
    .master("local[*]")
    .getOrCreate()
)

df = spark.read.parquet("data/output/employee.parquet")

print("=" * 60)
print("PARQUET VALIDATION")
print("=" * 60)

print(f"Total Records : {df.count()}")

df.printSchema()

df.show(10, truncate=False)

spark.stop()