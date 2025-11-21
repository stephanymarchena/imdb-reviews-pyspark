"""processing.py
Modularized processing code extracted from the notebook.
This file provides helper functions to run the map/reduce pipeline
described in the project. It expects a SparkSession and a DataFrame named imdb_df.
"""

from pyspark.sql import SparkSession
from pyspark.sql import functions as F

def create_spark(app_name='imdb_reviews_pyspark', master='local[*]'):
    """Create and return a SparkSession."""
    return SparkSession.builder.appName(app_name).master(master).getOrCreate()

def read_csv_to_df(spark, path, header=True, encoding='UTF-8'):
    """Read CSV into a Spark DataFrame using sensible defaults."""
    return spark.read.csv(path, header=header, quote='"', escape='"', encoding=encoding)

# --- Map/Reduce style helpers using RDDs (as in the academic exercise) ---

def map_sentiment_id(row):
    """Map function: (sentiment, int(id))"""
    try:
        return (row['sentiment'], int(row['id']))
    except Exception:
        return (row['sentiment'], 0)

def sum_ids_by_sentiment(imdb_df):
    """Return list of (sentiment, sum_of_ids) computed with map/reduce on RDDs."""
    rdd = imdb_df.rdd.map(map_sentiment_id)
    reduced = rdd.reduceByKey(lambda x, y: x + y)
    return reduced.collect()

def map_count_words_neg(row):
    """For negative sentiment rows, return (sentiment, (count_en, count_pt)) else None"""
    if row['sentiment'] != 'neg':
        return None
    text_en = row['text_en'] or ''
    text_pt = row['text_pt'] or ''
    count_en = len(text_en.split())
    count_pt = len(text_pt.split())
    return (row['sentiment'], (count_en, count_pt))

def sum_word_counts_neg(imdb_df):
    """Compute total word counts (en, pt) for negative sentiment rows using RDD map/reduce."""
    mapped = imdb_df.rdd.map(map_count_words_neg).filter(lambda x: x is not None)
    reduced = mapped.reduceByKey(lambda x, y: (x[0] + y[0], x[1] + y[1]))
    result = reduced.collect()
    # find 'neg' if exists
    for k, v in result:
        if k == 'neg':
            return v  # (total_en, total_pt)
    return (0, 0)

if __name__ == '__main__':
    # Example local run (requires pyspark installed and dataset available)
    spark = create_spark()
    imdb_df = read_csv_to_df(spark, 'data/imdb-reviews-pt-br.csv')
    print('Count rows:', imdb_df.count())
    ids = sum_ids_by_sentiment(imdb_df)
    print('Sum of IDs by sentiment (sample):', ids)
    word_counts_neg = sum_word_counts_neg(imdb_df)
    print('Word counts for negative sentiment (en, pt):', word_counts_neg)
