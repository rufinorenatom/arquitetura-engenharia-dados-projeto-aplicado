from pyspark.sql import SparkSession
from pyspark.sql.functions import col, from_json, window
from pyspark.sql.types import StructType, StringType, IntegerType, LongType, TimestampType

# Definição do schema JSON
schema = StructType() \
    .add("timestamp", LongType()) \
    .add("method", StringType()) \
    .add("status", IntegerType()) \
    .add("endpoint", StringType()) \
    .add("userAgent", StringType()) \
    .add("ip", StringType())

def main():
    
    spark = SparkSession.builder \
        .appName("API Log Processor") \
        .remote("sc://localhost:7077") \
        .getOrCreate()

    # Leitura de Kafka
    raw_df = spark.readStream \
        .format("json") \
        .option("host", "localhost") \
        .option("port", "9092") \
        .option("subscribe", "logs-raw") \
        .load()

    # Parsing e transformação
    parsed_df = raw_df.selectExpr("CAST(value AS STRING) AS json_str") \
        .select(from_json(col("json_str"), schema).alias("data")) \
        .select("data.*") \
        .withColumn("event_time", (col("timestamp") / 1000).cast(TimestampType()))

    # Exemplo de agregação por janela de 1 minuto
    agg_df = parsed_df \
        .withWatermark("event_time", "2 minutes") \
        .groupBy(
            window(col("event_time"), "1 minute"),
            col("endpoint"),
            col("status")
        ) \
        .count()

    # Escrita em HDFS
    query = agg_df.writeStream \
        .format("parquet") \
        .option("path", "/hdfs/api_logs/enriched") \
        .option("checkpointLocation", "/hdfs/checkpoints/api_logs") \
        .partitionBy("status") \
        .outputMode("append") \
        .start()

    query.awaitTermination()

if __name__ == "__main__":
    main()
