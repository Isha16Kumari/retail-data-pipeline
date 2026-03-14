"""Pipeline runner for the retail data pipeline.

Steps:
1) Ingest raw CSV
2) Clean the data
3) Transform into analytics tables
4) Validate
5) Persist results to Parquet
"""

from pyspark.sql import SparkSession
from pyspark.sql.functions import col, month, sum as spark_sum


def ingest(spark, raw_path="data/raw/sales_data.csv"):
    return spark.read.csv(raw_path, header=True, inferSchema=True)


def clean(df):
    return df.filter(col("sales") > 0)


def transform(df_clean):
    sales_by_region = (
        df_clean.groupBy("region").agg(spark_sum("sales").alias("total_sales"))
    )

    sales_by_category = (
        df_clean.groupBy("category").agg(spark_sum("sales").alias("total_sales"))
    )

    monthly_sales = (
        df_clean.withColumn("month", month(col("order_date")))
                .groupBy("month")
                .agg(spark_sum("sales").alias("total_sales"))
                .orderBy("month")
    )

    return sales_by_region, sales_by_category, monthly_sales


def validate(df_clean):
    invalid_sales = df_clean.filter(col("sales") < 0)
    missing_order_id = df_clean.filter(col("order_id").isNull())
    # duplicates = (
    #     df_clean.groupBy("order_id", "product_id", "customer_id", "order_date")
    #             .count()
    #             .filter(col("count") > 1)
    # )

    issues = []

    if invalid_sales.count() > 0:
        issues.append("invalid_sales")
        print("Invalid sales rows found:")
        invalid_sales.show(truncate=False)

    if missing_order_id.count() > 0:
        issues.append("missing_order_id")
        print("Missing order_id rows found:")
        missing_order_id.show(truncate=False)

    # if duplicates.count() > 0:
    #     issues.append("duplicates")
    #     print("Duplicate rows found:")
    #     duplicates.show(truncate=False)

    if not issues:
        print("Validation passed: no issues found.")

    return issues


def persist(sales_by_region, sales_by_category, monthly_sales, target_dir="data/processed"):
    import os
    os.makedirs(target_dir, exist_ok=True)

    sales_by_region.toPandas().to_csv(f"{target_dir}/sales_by_region.csv", index=False)
    print("Successfully wrote sales_by_region")

    sales_by_category.toPandas().to_csv(f"{target_dir}/sales_by_category.csv", index=False)
    print("Successfully wrote sales_by_category")

    monthly_sales.toPandas().to_csv(f"{target_dir}/monthly_sales.csv", index=False)
    print("Successfully wrote monthly_sales")


def main():
    print("Starting pipeline", flush=True)
    spark = SparkSession.builder.appName("RetailDataPipeline").config("spark.master", "local[1]").config("spark.sql.adaptive.enabled", "false").getOrCreate()

    df = ingest(spark)
    print("Ingested data", flush=True)
    df_clean = clean(df)
    print("Cleaned data", flush=True)

    try:
        issues = validate(df_clean)
        if issues:
            print("Pipeline completed with validation issues: ", issues, flush=True)
        else:
            print("Pipeline validation passed.", flush=True)
    except Exception as e:
        print(f"Error in validation: {e}", flush=True)
        return

    print("Starting transform", flush=True)
    sales_by_region, sales_by_category, monthly_sales = transform(df_clean)
    print("Transformed data", flush=True)

    print("Starting persist", flush=True)
    persist(sales_by_region, sales_by_category, monthly_sales)
    print("Persisted data", flush=True)

    spark.stop()
    print("Pipeline completed", flush=True)


if __name__ == "__main__":
    main()
