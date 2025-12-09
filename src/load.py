from pyspark.sql import SparkSession
from pyspark.sql.functions import col,desc,count,sum


def load_and_analyse(input_path,output_path):
    spark = SparkSession.builder \
    .appName("Youtube-Analytics") \
    .getOrCreate()

    # read cleaned data
    df = spark.read.parquet(input_path)
    print("Loaded cleaned Data")
    df.show(5)

    # Performing Analytics
    top_viedo = df.orderBy(desc("view_count")).limit(10)
    print("\nTop 10 most viewes videos : ")
    top_viedo.show()


    # No of viedos per category
    category_count = df.groupBy("categoryId").agg(count("*").alias("video_count"))
    print("\nViedos per Category: ")
    category_count.show()


    # Total likes
    likes_by_channel = df.groupBy("channelTitle").agg(sum("likes").alias("total_likes"))
    print("\nTotal Likes per channel :")
    likes_by_channel.orderBy(desc("total_likes")).show()

    # save analytics
    top_viedo.write.mode("overwrite").parquet(output_path + "/top_videos")
    category_count.write.mode("overwrite").parquet(output_path + "/category_count")
    likes_by_channel.write.mode("overwrite").parquet(output_path + "/likes_by_channel")


    print(f"\nAnalytics saved successfully at {output_path}")


if __name__ == "__main__": 
    input_path = r"C:\Users\HAI\Desktop\Project\data\processed\cleaned"
    output_path = r"C:\Users\HAI\Desktop\Project\data\analytics"


    load_and_analyse(input_path,output_path)

