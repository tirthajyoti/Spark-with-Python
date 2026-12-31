from pyspark.sql import SparkSession, functions as F
def test_dataframe_and_rdd_regression():
    spark=SparkSession.builder.master("local[2]").appName("regression").config("spark.ui.enabled","false").getOrCreate()
    try:
        df=spark.createDataFrame([("a",2),("a",3),("b",4)],["group","value"])
        result={r["group"]:r["total"] for r in df.groupBy("group").agg(F.sum("value").alias("total")).collect()}
        assert result=={"a":5,"b":4}
        assert spark.sparkContext.parallelize([1,2,3]).map(lambda n:n*n).sum()==14
    finally:
        spark.stop()
