import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns

plt.style.use("default")
                              #Task 1
a = pd.read_csv("dataset.csv")
a['type'].value_counts()

a['type'].value_counts().plot(kind='bar')
plt.title("Distribution of Movies vs TV Shows")
plt.xlabel("Content Type")
plt.ylabel("Count")
plt.show()

                                #Task 2
country_a = a.assign(country=a['country'].str.split(', ')).explode('country')

top_country = country_a['country'].value_counts().head(10)
top_country.plot(kind='bar')
plt.title("Top 10 Content Producing Countries")
plt.show()

a['date_added'] = pd.to_datetime(a['date_added'], errors='coerce')
a['year_added'] = a['date_added'].dt.year

a.groupby('year_added').size().plot()
plt.title("Titles Added Over the Years")
plt.xlabel("Year")
plt.ylabel("Number of Titles")
plt.show()

                                 #Task 3

a['date_added'] = pd.to_datetime(a['date_added'], errors='coerce')
a['year_added'] = a['date_added'].dt.year

a.groupby('year_added').size().plot()
plt.title("Titles Added Over the Years")
plt.xlabel("Year")
plt.ylabel("Number of Titles")
plt.show()


                                      #Task 4

a['rating'].value_counts().head(10)
a['rating'].value_counts().head(10).plot(kind='bar')
plt.title("Most Common Content Ratings")
plt.show()

                                    #Task 5

genre_a = a.assign(listed_in=a['listed_in'].str.split(', ')).explode('listed_in')
genre_a['listed_in'].value_counts().head(10)
genre_a['listed_in'].value_counts().head(10).plot(kind='barh')
plt.title("Top Genres on Netflix")
plt.show()

                                    #Task 6

a['content_age'] = a['year_added'] - a['release_year']
a.groupby('type')['content_age'].mean()

                                    #Task 7

genre_a.groupby('year_added')['listed_in'].nunique().plot()
plt.title("Genre Diversity Over Time")
plt.xlabel("Year")
plt.ylabel("Unique Genres")
plt.show()

                                    #Task 8

country_share = country_a['country'].value_counts(normalize=True) * 100
country_share.head(5)

                                     #Task 9


a[a['type']=='Movie'].groupby('year_added')['rating'].value_counts(normalize=True).unstack().fillna(0).plot()
plt.title("Movies Ratings Trend")
plt.show()
a[a['type']=='TV Show'].groupby('year_added')['rating'].value_counts(normalize=True).unstack().fillna(0).plot()
plt.title("TV Shows Ratings Trend")
plt.show()



                                     #Task 10

country_share = country_a['country'].value_counts(normalize=True) * 100
print("Top 5 countries share:", country_share.head(5).sum())
country_share.head(5).plot(kind='bar')
plt.title("Top 5 Countries Content Share")
plt.show()

                                        #Conclusion
# This code performs an in-depth analysis of Netflix's content library using a dataset
# Netflix has more Movies than TV Shows, with a steady increase in
# titles added over the years. The majority of content comes from 
# a few countries, while popular genres are Drama, Comedy, and Documentary.
# Most titles are rated TV-MA, R, or PG-13, and the platform generally adds
# newer content. Genre diversity has grown over time, but reliance on a few
# countries for content is high, posing a potential strategic risk.
                                   