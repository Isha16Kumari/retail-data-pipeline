"""Transformation notebook script.

Perform basic transformations like cleaning, aggregation, and generating analytics tables.
"""

from pyspark.sql import SparkSession
from pyspark.sql.functions import col, month, sum as spark_sum


def main():
    spark = SparkSession.builder.appName("RetailPipeline_Transformation").getOrCreate()

    df = spark.read.csv(
        "../data/raw/sales_data.csv",
        header=True,
        inferSchema=True
    )

    # Basic cleaning (same as data cleaning step, but in a transformation context)
    df_clean = (
        df.dropDuplicates()
          .filter(col("sales") > 0)
          .dropna()
    )

    # Total sales by region
    sales_by_region = (
        df_clean.groupBy("region")
                .agg(spark_sum("sales").alias("total_sales"))
    )

    # Total sales by category
    sales_by_category = (
        df_clean.groupBy("category")
                .agg(spark_sum("sales").alias("total_sales"))
    )

    # Monthly sales
    monthly_sales = (
        df_clean.withColumn("month", month(col("order_date")))
                .groupBy("month")
                .agg(spark_sum("sales").alias("total_sales"))
                .orderBy("month")
    )

    print("=== Sales by Region ===")
    sales_by_region.show(truncate=False)

    print("=== Sales by Category ===")
    sales_by_category.show(truncate=False)

    print("=== Monthly Sales ===")
    monthly_sales.show(truncate=False)

    spark.stop()


if __name__ == "__main__":
    main()
