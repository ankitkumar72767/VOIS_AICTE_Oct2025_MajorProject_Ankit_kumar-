# ---------------------------- IMPORTS ----------------------------
import pandas as pd
import plotly.express as px
import streamlit as st
from streamlit_option_menu import option_menu

# ---------------------------- PAGE CONFIG ----------------------------
st.set_page_config(
    page_title="Netflix Dataset Analysis",
    page_icon="🎬",
    layout="wide"
)

# ---------------------------- LOAD DATA ----------------------------
df = pd.read_csv("Netflix Dataset.csv")
df.columns = df.columns.str.strip()  # Remove whitespace from column names

# Handle Release Year
if 'Release Year' not in df.columns:
    if 'Release Date' in df.columns:
        df['Release Year'] = pd.to_datetime(df['Release Date'], errors='coerce').dt.year
    else:
        df['Release Year'] = None
df['Release Year'] = pd.to_numeric(df['Release Year'], errors='coerce')

# Identify genre column
possible_genres = [col for col in ['Listed_in', 'Genres', 'Genre'] if col in df.columns]
if possible_genres:
    genre_col = possible_genres[0]
    df['Genre'] = df[genre_col].fillna("Unknown")
else:
    df['Genre'] = "Unknown"

# ---------------------------- SIDEBAR NAVIGATION ----------------------------
with st.sidebar:
    selected = option_menu(
        "Navigation",
        ["Home", "Dataset Overview", "Movies vs TV Shows", "Genre Trends", "Country Analysis", "Time Trend Analysis", "Recommendations"],
        icons=["house", "table", "film", "bar-chart", "globe", "clock", "lightbulb"],
        menu_icon="cast",
        default_index=0,
        styles={
            "container": {"padding": "5px", "background-color": "#111"},
            "icon": {"color": "red", "font-size": "22px"},
            "nav-link": {"color": "white", "font-size": "18px", "text-align": "left", "margin": "5px"},
            "nav-link-selected": {"background-color": "red"},
        }
    )

# ---------------------------- HOME PAGE ----------------------------
if selected == "Home":
    st.title("🎬 Netflix Dataset Analysis")
    st.markdown("""
        <div style='background-color:black; padding:20px; border-radius:10px'>
        <h2 style='color:red;'>Welcome to the Netflix Dataset Analysis Project 📊</h2>
        <p style='color:white; font-size:18px'>
        This app analyzes <b>7,789 records</b> of Netflix content from <b>2008 - 2021</b>.  
        Explore interactive visualizations & insights:
        </p>
        <ul style='color:white; font-size:16px'>
            <li>🎥 Distribution of Movies vs TV Shows</li>
            <li>🎭 Popular Genres & their Trends</li>
            <li>🌍 Country-wise Content Contribution</li>
            <li>⏳ Time Trend Analysis</li>
            <li>📌 Strategic Recommendations</li>
        </ul>
        </div>
        """, unsafe_allow_html=True)
    st.image("https://cdn.corporatefinanceinstitute.com/assets/netflix.png", use_container_width=True)

    col1, col2, col3 = st.columns(3)
    col1.metric("Total Titles", df.shape[0])
    col2.metric("Movies", df[df['Category'] == "Movie"].shape[0])
    col3.metric("TV Shows", df[df['Category'] == "TV Show"].shape[0])

# ---------------------------- DATASET OVERVIEW ----------------------------
elif selected == "Dataset Overview":
    st.title("📊 Dataset Overview")
    st.write("### First 10 Rows of Dataset")
    st.dataframe(df.head(10), use_container_width=True)
    st.write("### Missing Values")
    st.dataframe(df.isnull().sum().to_frame("Missing Values"), use_container_width=True)
    st.write("### Full Dataset Preview")
    st.dataframe(df, use_container_width=True)

# ---------------------------- MOVIES vs TV SHOWS ----------------------------
elif selected == "Movies vs TV Shows":
    st.title("🎥 Movies vs TV Shows")
    counts = df['Category'].value_counts().reset_index()
    counts.columns = ['Category', 'Count']
    fig = px.bar(counts, x='Category', y='Count', color='Category', text='Count',
                 title="Distribution of Movies and TV Shows",
                 color_discrete_sequence=px.colors.qualitative.Set2)
    st.plotly_chart(fig, use_container_width=True)

# ---------------------------- GENRE TRENDS ----------------------------
elif selected == "Genre Trends":
    st.title("🎭 Genre Trends")
    genre_counts = df['Genre'].value_counts().head(10).reset_index()
    genre_counts.columns = ['Genre', 'Count']
    genre_counts = genre_counts.sort_values(by='Count', ascending=True)  # Sort for better horizontal bar
    fig = px.bar(genre_counts, y='Genre', x='Count', orientation='h', text='Count',
                 title="Top 10 Genres",
                 color='Genre', color_discrete_sequence=px.colors.sequential.Viridis)
    st.plotly_chart(fig, use_container_width=True)

# ---------------------------- COUNTRY ANALYSIS ----------------------------
elif selected == "Country Analysis":
    st.title("🌍 Country Analysis")
    country_counts = df['Country'].value_counts().head(10).reset_index()
    country_counts.columns = ['Country', 'Count']
    country_counts = country_counts.sort_values(by='Count', ascending=True)
    fig = px.bar(country_counts, y='Country', x='Count', orientation='h', text='Count',
                 title="Top Countries by Netflix Content",
                 color='Country', color_discrete_sequence=px.colors.sequential.Viridis)
    st.plotly_chart(fig, use_container_width=True)

# ---------------------------- TIME TREND ANALYSIS ----------------------------
elif selected == "Time Trend Analysis":
    st.title("⏳ Time Trend Analysis")
    df_years = df.dropna(subset=['Release Year'])

    # Movies vs TV Shows over years
    counts_year = df_years.groupby(['Release Year', 'Category']).size().reset_index(name='Count')
    fig = px.line(counts_year, x='Release Year', y='Count', color='Category', markers=True,
                  title="Movies vs TV Shows Over Years")
    st.plotly_chart(fig, use_container_width=True)

    # Genre trend over years (Top 5 genres)
    top_genres = df['Genre'].value_counts().head(5).index.tolist()
    df_top_genres = df_years[df_years['Genre'].isin(top_genres)]
    genre_trend = df_top_genres.groupby(['Release Year', 'Genre']).size().reset_index(name='Count')
    fig = px.line(genre_trend, x='Release Year', y='Count', color='Genre', markers=True,
                  title="Top 5 Genre Trends Over Years")
    st.plotly_chart(fig, use_container_width=True)

# ---------------------------- RECOMMENDATIONS ----------------------------
elif selected == "Recommendations":
    st.title(" Strategic Recommendations")
    st.markdown("""
        <div style='background-color:#1a1a1a; padding:20px; border-radius:10px;'>
        <h3 style='color:#FF0000;'> Business Growth Strategies for Netflix</h3>
        <ul style='color:white; font-size:16px;'>
            <li><b>🎬 Strengthen Netflix Originals:</b> Invest in unique, high-quality shows and movies to reduce dependency on third-party studios.</li>
            <li><b>🌍 Global Expansion:</b> Target emerging markets (India, Africa, Southeast Asia) with affordable regional subscription models.</li>
            <li><b>🎭 Diversify Content Genres:</b> Focus on underrepresented categories such as Anime, Documentaries, and Regional Drama to attract new audiences.</li>
            <li><b>🌐 Regional Language Content:</b> Produce more multi-language series and dubbing/subtitle options to boost engagement.</li>
            <li><b>📊 Data-Driven Recommendations:</b> Use AI & ML to enhance personalized recommendations and reduce churn rate.</li>
            <li><b>🤝 Partnerships & Collaborations:</b> Collaborate with local studios and telecom providers for bundled subscriptions.</li>
        </ul>
        </div>
        """, unsafe_allow_html=True)


