import pandas as pd 

df=pd.read_csv("listings.csv")
print(df.columns)

df['price'] = (
    df['price']
    .replace(r'[\$,]', '', regex=True)
    .astype(float)
)
df = df[df['price'] > 0]

print(df['price'].head())
print(df['price'].describe())

print("Listings:",len(df))
print("Average price:",round(df['price'].mean(),2))
print("Median:",df['price'].median())
print(df['room_type'].value_counts(normalize=True)*100)

bins=[0, 174, 260, 400, 740,df['price'].max()]
labels=['Budget','Mid','Upper-Mid','Premium','Luxury']
df['price_segment']=pd.cut(df['price'],bins=bins,labels=labels)
print(df[['price','price_segment']].head())

print(df['price'].quantile([0.2, 0.4, 0.6, 0.8]))
print(df['price_segment'].value_counts(normalize=True) * 100)

df['number_of_reviews']=df['number_of_reviews'].fillna(0)

print(df['number_of_reviews'].describe())

df['availability_365']=df['availability_365'].fillna(365)
df['estimated_occupancy']=365-df['availability_365']
df['occupancy_rate']=df['estimated_occupancy']/365

print(df['occupancy_rate'].describe())

df['estimated_revenue'] = df['price'] * df['estimated_occupancy']

print("REVENUE CHECK")
print(df['estimated_revenue'].describe())

df.to_csv("airbnb_analysis_ready.csv",index=False)

price_segment_summary=(
    df.groupby('price_segment')
    .agg(
        avg_price=('price','mean'),
        avg_occupancy=('occupancy_rate','mean'),
        avg_revenue=('estimated_revenue','mean'),
        listings=('price','count')
    )
    .reset_index()
)

price_segment_summary.to_csv(
    "airbnb_price_segment_summary.csv",
    index=False
)

