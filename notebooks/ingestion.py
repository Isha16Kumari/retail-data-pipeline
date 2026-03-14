"""Ingestion notebook script.

Load raw CSV into a Spark DataFrame and show the first rows.
"""

from pyspark.sql import SparkSession


def main():
    spark = SparkSession.builder.appName("RetailPipeline_Ingestion").getOrCreate()

    df = spark.read.csv(
        "../data/raw/sales_data.csv",
        header=True,
        inferSchema=True
    )

    print("=== Schema ===")
    df.printSchema()

    print("=== Sample Rows ===")
    df.show(10, truncate=False)

    spark.stop()


if __name__ == "__main__":
    main()
