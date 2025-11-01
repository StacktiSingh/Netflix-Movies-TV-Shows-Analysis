from flask import Flask, render_template, request
import pandas as pd
import matplotlib
matplotlib.use('Agg')  # Use non-GUI backend
import matplotlib.pyplot as plt
import seaborn as sns
from collections import Counter
import io, base64

app = Flask(__name__)

df = pd.read_csv('data/netflix_titles.csv')

df['director'] = df['director'].fillna('Unknown')
df['cast'] = df['cast'].fillna('Unknown')
df['country'] = df['country'].fillna('Unknown')
df['rating'] = df['rating'].fillna('Not Rated')
df['date_added'] = pd.to_datetime(df['date_added'], errors='coerce')
df.dropna(subset=['date_added', 'duration'], inplace=True)
df['year_added'] = df['date_added'].dt.year


# _____Helper function to convert plot into base64 _____

def fig_to_base64(fig):
    buf = io.BytesIO()
    fig.tight_layout()
    fig.savefig(buf, format='png', bbox_inches='tight')
    buf.seek(0)
    return base64.b64encode(buf.getvalue()).decode('utf-8')

@app.route('/')
def home():
    fig, ax = plt.subplots(figsize=(5, 3))
    sns.countplot(data=df, x='type', hue='type', legend=False, palette='Reds_r', ax=ax)
    plt.title('Movies vs Tv Shows on Netflix')
    plt.xlabel('Type')
    plt.ylabel('Count')
    chart = fig_to_base64(fig)
    plt.close(fig)

    total_titles = len(df)
    total_movies = len(df[df['type'] == 'Movie'])
    total_shows = len(df[df['type'] == 'TV Show'])
    top_genre = df['listed_in'].value_counts().idxmax()

    return render_template('home.html', chart=chart, total_titles=total_titles, total_movies=total_movies, total_shows=total_shows, top_genre=top_genre)

@app.route('/trends')
def trends():
    # --- Trend 1: Number of Titles Released per Year ---
    trend_data = df.groupby(['year_added', 'type']).size().reset_index(name='count')

    # --- Plot 1: Growth of Content Over Years ---
    fig1, ax1 = plt.subplots(figsize=(7, 4))
    sns.lineplot(data=trend_data, x='year_added', y='count', hue='type', marker='o', color='crimson')
    plt.title("Movies and TV Shows added over the years")
    plt.xlabel("Year added")
    plt.ylabel("Count")
    plt.legend(title='Type', loc='upper left')
    plt.grid(True, alpha=0.3)
    chart1 = fig_to_base64(fig1)
    plt.close(fig1)

    # --- Trend 2: Top 5 Genres Over the Years ---
    genre_df = df.dropna(subset=['listed_in', 'year_added'])
    genre_df['main_genre'] = genre_df['listed_in'].apply(lambda x: x.split(',')[0])
    top_genres = genre_df['main_genre'].value_counts().nlargest(5).index
    genre_filtered = genre_df[genre_df['main_genre'].isin(top_genres)]

    fig2, ax2 = plt.subplots(figsize=(7, 4))
    sns.countplot(data=genre_filtered, x='year_added', hue='main_genre', palette='coolwarm', ax=ax2)
    plt.title("Top 5 Genres Added Over Time")
    plt.xlabel("Year Added")
    plt.ylabel("Count")
    plt.xticks(rotation=60)
    plt.legend(title="Genre", bbox_to_anchor=(1.05, 1), loc='upper left')
    chart2 = fig_to_base64(fig2)
    plt.close(fig2)

    return render_template('trends.html', chart1=chart1, chart2=chart2)

@app.route('/country')
def country():
    # Drop nulls and clean
    df_country = df.copy()
    df_country['country'] = df_country['country'].fillna('Unknown')
    df_country = df_country[df_country['country'] != 'Unknown']

    # Split country names and count occurrences
    country_list = df_country['country'].str.split(',').apply(lambda x: [i.strip() for i in x])
    country_count = Counter(country for countries in country_list for country in countries)

    # Convert to DataFrame
    country_df = pd.DataFrame(country_count.items(), columns=['Country', 'Count'])
    country_df = country_df.sort_values(by='Count', ascending=False)

    # ---- Visualization ----
    top10 = country_df.head(10)
    fig3, ax3 = plt.subplots(figsize=(8, 5))
    plt.barh(top10['Country'][::-1], top10['Count'][::-1], color='crimson')
    plt.title('Top 10 Countries by Number of Netflix Titles')
    plt.xlabel('Number of Titles')
    plt.ylabel('Country')
    plt.tight_layout()

    # Save plot as base64 to display in HTML
    chart3 = fig_to_base64(fig3)
    plt.close(fig3)

    return render_template('country.html', chart3=chart3, table_data=country_df.head(20).values.tolist())

@app.route('/ratings')
def ratings():
    fig1, ax1 = plt.subplots(figsize=(8, 5))
    sns.countplot(data=df, y='rating', order=df['rating'].value_counts().index, palette='coolwarm', ax=ax1)
    ax1.set_title('Distribution of titles by ratings', fontsize=13, color='crimson')
    ax1.set_xlabel('Number of titles')
    ax1.set_ylabel('Ratings')
    plt.tight_layout()
    chart1 = fig_to_base64(fig1)
    plt.close(fig1)

    # Rating Distribution by Type ( Movies and TV Shows )
    fig2, ax2 = plt.subplots(figsize=(8, 5))
    sns.countplot(data=df, x='rating', hue='type', palette='Set2', ax=ax2)
    plt.title("Ratings by Content Type", fontsize=13, color='crimson')
    plt.xlabel("Rating")
    plt.ylabel("Count")
    plt.xticks(rotation=45)
    plt.legend(title='Type')
    plt.tight_layout()

    chart2 = fig_to_base64(fig2)
    plt.close(fig2)

    # quick stats
    total_titles = df.shape[0]
    unique_ratings = df['rating'].nunique()
    top_rating = df['rating'].value_counts().idxmax()
    top_rating_count = df['rating'].value_counts().max()

    return render_template('ratings.html',
                           chart1=chart1,
                           chart2=chart2,
                           total_titles=total_titles,
                           unique_ratings=unique_ratings,
                           top_rating=top_rating,
                           top_rating_count=top_rating_count)





if __name__ == '__main__':
    app.run(debug=True)

