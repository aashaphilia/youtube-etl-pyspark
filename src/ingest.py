from pyspark.sql import SparkSession

def load_raw_data(input_path):
    spark = SparkSession.builder \
        .appName("YouTube-Ingestion") \
        .getOrCreate()
    
    df = (
        spark.read
            .option("header", "true")
            .option("inferSchema", "true")
            .option("multiLine", "true")
            .option("escape", "\"")
            .option("quote", "\"")
            .option("wholeFile", "true")
            .option("sep", ",")
            .csv(input_path)
    )
    return df


if __name__ == "__main__":
    input_path = r"C:\Users\HAI\Desktop\Project\data\raw\US_youtube_trending_data.csv"
    output_path = r"C:\Users\HAI\Desktop\Project\data\processed\clean_youtube_data"

    df = load_raw_data(input_path)
    print("\nRaw Data Loaded Successfully!\n")
    df.show(5)
