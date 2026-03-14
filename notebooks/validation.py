"""Validation notebook script.

Run data quality checks after ingestion/cleaning.
"""

from pyspark.sql import SparkSession
from pyspark.sql.functions import col


def main():
    spark = SparkSession.builder.appName("RetailPipeline_Validation").getOrCreate()

    df = spark.read.csv(
        "../data/raw/sales_data.csv",
        header=True,
        inferSchema=True
    )

    df_clean = (
        df.dropDuplicates()
          .filter(col("sales") > 0)
          .dropna()
    )

    # Validation checks
    invalid_sales = df_clean.filter(col("sales") < 0)
    missing_order_id = df_clean.filter(col("order_id").isNull())
    duplicates = (
        df_clean.groupBy("order_id", "product_id", "customer_id", "order_date")
                .count()
                .filter(col("count") > 1)
    )

    if invalid_sales.count() > 0:
        print("Invalid sales rows found:")
        invalid_sales.show(truncate=False)
    else:
        print("No invalid sales found.")

    if missing_order_id.count() > 0:
        print("Missing order_id rows found:")
        missing_order_id.show(truncate=False)
    else:
        print("No missing order_id found.")

    if duplicates.count() > 0:
        print("Duplicate rows found:")
        duplicates.show(truncate=False)
    else:
        print("No duplicates found.")

    spark.stop()


if __name__ == "__main__":
    main()
