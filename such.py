import numpy as np
import pandas as pd

#import basic visualization libraries
import matplotlib.pyplot as plt
import seaborn as sns
#clean columns

from google.colab import drive
drive.mount('/content/drive')

!ls drive/'My Drive'/ML_Process_Data_Files/Section_6_EDA

#read in data
df_agg = pd.read_csv('drive/My Drive/ML_Process_Data_Files/Section_6_EDA/Aggregated_Metrics_By_Video.csv',encoding='utf-8')
df_agg_country_sub = pd.read_csv('drive/My Drive/ML_Process_Data_Files/Section_6_EDA/Aggregated_Metrics_By_Country_And_Subscriber_Status.csv', encoding='utf-8')
df_ts = pd.read_csv('drive/My Drive/ML_Process_Data_Files/Section_6_EDA/Video_Performance_Over_Time.csv', encoding='utf-8')
df_comments = pd.read_csv('drive/My Drive/ML_Process_Data_Files/Section_6_EDA/All_Comments_Final.csv', encoding='utf-8')

#look at columns for each dataframe
print(df_agg.columns)
print(df_agg_country_sub.columns)
print(df_ts.columns)
print(df_comments.columns)

#the column headers have some extra non-ascii characters, we need to clean them up before we do our analysis
#this goes through each column and removes all the non-ascii characters

newcols =[x.encode("ascii", "ignore").decode('utf-8') for x in df_agg.columns]
df_agg.columns = newcols

df_agg.columns

#Using .describe() gives us basic descriptive statistics for all of our numeric data. From this we can see which variables we might want to explore more.
#We can see things like: which variables might have outliers, which might have skew, or which have a wide range of values
df_agg.describe()