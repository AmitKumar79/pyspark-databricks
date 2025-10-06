from pyspark.sql import SparkSession
spark = SparkSession.builder.appName("BronzeToSilver").getOrCreate()
bronze = spark.read.json("data/bronze/")
silver = bronze.filter("amount > 0")
silver.write.mode("overwrite").parquet("data/silver/")
print("✅ Bronze to Silver complete.")
