from pyspark.sql import SparkSession
from pyspark.sql.functions import col

def transform_data(input_path, output_path):
    spark = SparkSession.builder \
            .appName("YouTube-Transformation") \
            .getOrCreate()

    df = spark.read.csv(
        input_path,
        header=True,
        inferSchema=True,
        multiLine=True
    )

    print("Loaded raw CSV successfully!")
    df.show(5)

    # Basic cleaning: remove rows where video_id is NULL or malformed
    cleaned = df.filter(col("video_id").isNotNull())

    print("Cleaned data:")
    cleaned.show(5)

    cleaned.write.mode("overwrite").parquet(output_path)
    print(f"Transformation completed! Output saved at: {output_path}")

if __name__ == "__main__":
    input_path = r"C:\Users\HAI\Desktop\Project\data\raw\US_youtube_trending_data.csv"
    output_path = r"C:\Users\HAI\Desktop\Project\data\processed\cleaned"

    transform_data(input_path, output_path)
