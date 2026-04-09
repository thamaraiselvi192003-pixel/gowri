import streamlit as st
import pandas as pd

df = pd.read_csv(r"C:\Users\Thamaraiselvi V\OneDrive\Pictures\anime mini project\anime.csv")
# -------- BACKGROUND --------
def set_login_bg():
    st.markdown(
        """
        <style>
        .stApp {
            background-image: url("https://i.pinimg.com/1200x/cb/ef/79/cbef79e83fac50b08264deb605f05372.jpg");
            background-size: cover;
            background-position: center;
            background-attachment: fixed;
        }
        </style>
        """,
        unsafe_allow_html=True
    )
                
# -------- SESSION --------
if "users" not in st.session_state:
    st.session_state.users = {"admin": "1234"}

if "logged_in" not in st.session_state:
    st.session_state.logged_in = False
    # ================= SESSION =================
if "ratings" not in st.session_state:
    st.session_state.ratings = {}

# -------- LOGIN PAGE --------
def login():
    set_login_bg()

    st.markdown("<h1 style='text-align:center;color:white;'>🎌 Anime Explorer Login</h1>", unsafe_allow_html=True)

    username = st.text_input("Username")
    password = st.text_input("Password", type="password")

    if st.button("Login"):
        if username in st.session_state.users and st.session_state.users[username] == password:
            st.session_state.logged_in = True
            st.success("Login Successful ✅")
            st.rerun()
        else:
            st.error("Invalid Username or Password ❌")

# -------- SIGNUP PAGE --------
def signup():
    set_login_bg()

    st.markdown("<h1 style='text-align:center;color:white;'>📝 Create Account</h1>", unsafe_allow_html=True)

    new_user = st.text_input("Create Username")
    new_pass = st.text_input("Create Password", type="password")

    if st.button("Sign Up"):
        if new_user in st.session_state.users:
            st.warning("Username already exists ⚠")
        else:
            st.session_state.users[new_user] = new_pass
            st.success("Account Created Successfully ✅")
            st.info("Now go to Login page")

# -------- PAGE SELECT --------
if not st.session_state.logged_in:

    menu = st.sidebar.selectbox(
        "Menu",
        ["Login", "Sign Up"]
    )

    if menu == "Login":
        login()
    else:
        signup()

    st.stop()

# -------- AFTER LOGIN --------
st.title("🎌 Anime Explorer")
st.success("Welcome to Anime Explorer 🎉")

# Logout button
if st.sidebar.button("Logout"):
    st.session_state.logged_in = False
    st.rerun()

# ---------------- USER DATABASE ----------------
if "users" not in st.session_state:
    st.session_state.users = {
        "admin": "1234"
    }

if "logged_in" not in st.session_state:
    st.session_state.logged_in = False

if "username" not in st.session_state:
    st.session_state.username = ""

# ---------------- CUSTOM STYLE ----------------
st.markdown("""
<style>
.login-box{
background:#262730;
padding:40px;
border-radius:10px;
width:400px;
margin:auto;
text-align:center;
box-shadow:0px 0px 15px rgba(255,107,107,0.4);
}
.title{
font-size:35px;
color:#ff6b6b;
text-align:center;
font-weight:bold;
}
</style>
""", unsafe_allow_html=True)

# ---------------- LOGIN FUNCTION ----------------
def login():
    st.markdown("<div class='title'>🎌 Anime Explorer Login</div>", unsafe_allow_html=True)

    with st.container():
        st.markdown("<div class='login-box'>", unsafe_allow_html=True)

        tab1, tab2 = st.tabs(["🔐 Login", "📝 Signup"])

        # -------- LOGIN TAB --------
        with tab1:
            username = st.text_input("Username")
            password = st.text_input("Password", type="password")

            if st.button("Login"):
                if username in st.session_state.users and st.session_state.users[username] == password:
                    st.session_state.logged_in = True
                    st.session_state.username = username
                    st.success("Login Successful ✅")
                    st.rerun()
                else:
                    st.error("Invalid Username or Password ❌")

        # -------- SIGNUP TAB --------
        with tab2:
            new_user = st.text_input("Create Username")
            new_pass = st.text_input("Create Password", type="password")

            if st.button("Signup"):
                if new_user in st.session_state.users:
                    st.warning("User already exists ⚠️")
                else:
                    st.session_state.users[new_user] = new_pass
                    st.success("Account created successfully ✅")

        st.markdown("</div>", unsafe_allow_html=True)

# ---------------- LOGOUT ----------------
def logout():
    st.session_state.logged_in = False
    st.session_state.username = ""
    st.rerun()

# ---------------- AUTH CHECK ----------------
if not st.session_state.logged_in:
    login()
    st.stop()

# ---------------- SIDEBAR ----------------
with st.sidebar:
    st.success(f"Logged in as {st.session_state.username}")
    if st.button("🚪 Logout"):
        logout()# ==================== LOGIN SYSTEM ====================

users = {
    "admin": "1234",
    "anime": "otaku",
    "user": "password"
}

if "logged_in" not in st.session_state:
    st.session_state.logged_in = False

def login_page():
    st.title("🔐 Anime Explorer Login")

    username = st.text_input("Username")
    password = st.text_input("Password", type="password")

    if st.button("Login"):
        if username in users and users[username] == password:
            st.session_state.logged_in = True
            st.success("Login Successful ✅")
            st.rerun()
        else:
            st.error("Invalid Username or Password ❌")

def logout():
    st.session_state.logged_in = False
    st.rerun()

if not st.session_state.logged_in:
    login_page()
    st.stop()
import streamlit as st
import pandas as pd
import plotly.express as px
import plotly.graph_objects as go
from ast import literal_eval
import numpy as np
import os

# ==================== PAGE CONFIGURATION ====================
st.set_page_config(
    page_title="Anime Database Explorer",
    page_icon="🎌",
    layout="wide",
    initial_sidebar_state="expanded"
)

# ==================== CUSTOM CSS ====================
st.markdown("""
<style>
    .stApp {
        background-color: #0e1117;
    }
    .main-header {
        font-size: 3rem;
        color: #ff6b6b;
        text-align: center;
        margin-bottom: 2rem;
        font-weight: 800;
        text-shadow: 2px 2px 4px rgba(0,0,0,0.3);
    }
    .anime-card {
        background-color: #262730;
        padding: 1.5rem;
        border-radius: 10px;
        margin-bottom: 1rem;
        border-left: 5px solid #ff6b6b;
        transition: transform 0.3s;
    }
    .anime-card:hover {
        transform: translateY(-5px);
        box-shadow: 0 5px 15px rgba(255,107,107,0.3);
    }
    .anime-title {
        font-size: 1.5rem;
        color: #ff6b6b;
        font-weight: 600;
        margin-bottom: 0.5rem;
    }
    .anime-meta {
        color: #a0a0a0;
        font-size: 0.9rem;
        margin-bottom: 0.5rem;
    }
    .score-badge {
        background-color: #ff6b6b;
        color: white;
        padding: 0.3rem 0.8rem;
        border-radius: 20px;
        font-weight: 600;
        display: inline-block;
    }
    .genre-tag {
        background-color: #3d3d4a;
        color: white;
        padding: 0.2rem 0.8rem;
        border-radius: 15px;
        display: inline-block;
        margin: 0.2rem;
        font-size: 0.8rem;
    }
</style>
""", unsafe_allow_html=True)

# ==================== DATA LOADING FUNCTION ====================
@st.cache_data(ttl=3600)
def load_data():
    """Load and preprocess the anime data"""
    try:
        # Try multiple possible file paths
        possible_paths = [
            r'C:\Users\Thamaraiselvi V\OneDrive\Pictures\anime mini project\animes.csv',
            'animes.csv',
            'anime.csv',
            'data/animes.csv'
        ]
        
        df = None
        for path in possible_paths:
            if os.path.exists(path):
                df = pd.read_csv(path)
                st.success(f"✅ Data loaded successfully from {path}")
                break
        
        if df is None:
            st.error("❌ Could not find the data file. Please check the file path.")
            return pd.DataFrame()
        
        # Print column names for debugging
        print("Columns in dataset:", df.columns.tolist())
        
        # Handle genres column - it might be stored differently
        if 'genre' in df.columns and 'genres' not in df.columns:
            df['genres'] = df['genre']
        
        # Convert string representations of lists to actual lists
        if 'genres' in df.columns:
            def parse_genres(x):
                if pd.isna(x):
                    return []
                if isinstance(x, list):
                    return x
                if isinstance(x, str):
                    # Try to parse as list
                    try:
                        if x.startswith('[') and x.endswith(']'):
                            return literal_eval(x)
                    except:
                        pass
                    # Split by comma
                    return [g.strip() for g in x.split(',') if g.strip()]
                return [str(x)]
            
            df['genres'] = df['genres'].apply(parse_genres)
        else:
            st.warning("⚠️ No genres column found in the dataset")
            df['genres'] = [[] for _ in range(len(df))]
        
        # Handle numeric columns
        numeric_cols = ['score', 'ranked', 'episodes', 'members', 'popularity']
        for col in numeric_cols:
            if col in df.columns:
                df[col] = pd.to_numeric(df[col], errors='coerce')
            else:
                df[col] = np.nan
        
        # Extract year from aired column
        if 'aired' in df.columns:
            df['year'] = df['aired'].str.extract(r'(\d{4})').astype(float)
        else:
            df['year'] = np.nan
        
        # Ensure image URLs are valid
        if 'img_url' not in df.columns:
            df['img_url'] = 'https://via.placeholder.com/150'
        
        # Ensure link column exists
        if 'link' not in df.columns:
            df['link'] = '#'
        
        return df
        
    except Exception as e:
        st.error(f"❌ Error loading data: {str(e)}")
        import traceback
        traceback.print_exc()
        return pd.DataFrame()

# ==================== LOAD DATA ====================
df = load_data()

# Check if data loaded successfully
if df.empty:
    st.error("Failed to load data. Please check if the CSV file exists in the correct location.")
    st.info("Expected file path: C:\\Users\\Thamaraiselvi V\\OneDrive\\Pictures\\anime mini project\\animes.csv")
    st.stop()

# ==================== GET ALL GENRES ====================
def get_all_genres(df):
    """Extract all unique genres from the dataframe"""
    all_genres = set()
    for genres in df['genres'].dropna():
        if isinstance(genres, list):
            all_genres.update(genres)
    return sorted(all_genres)

all_genres = get_all_genres(df)

# ==================== SIDEBAR ====================
with st.sidebar:
    st.image("https://cdn.myanimelist.net/img/sp/icon/apple-touch-icon-256.png", width=100)
    st.markdown("## 🎌 Anime Explorer")
    st.markdown("---")
    
    # Navigation
    page = st.radio(
    "Navigation",
    ["🏠 Home", "🔍 Search", "📊 Statistics", "🎯 Recommendations", "⭐ Top Rated", "⭐ Rating"]
)
    
    st.markdown("---")
    
    # Filters (persistent across pages)
    st.markdown("### Filters")
    
    # Genre filter
    if all_genres:
        selected_genres = st.multiselect("Select Genres", all_genres)
    else:
        selected_genres = []
        st.info("No genres available")
    
    # Score range
    min_score = float(df['score'].min()) if not pd.isna(df['score'].min()) else 0
    max_score = float(df['score'].max()) if not pd.isna(df['score'].max()) else 10
    score_range = st.slider(
        "Score Range",
        min_value=0.0,
        max_value=10.0,
        value=(min_score, max_score),
        step=0.1
    )
    
    # Year range
    min_year = int(df['year'].min()) if not pd.isna(df['year'].min()) else 1960
    max_year = int(df['year'].max()) if not pd.isna(df['year'].max()) else 2024
    year_range = st.slider(
        "Year Range",
        min_value=min_year,
        max_value=max_year,
        value=(min_year, max_year)
    )
    
    # Episode filter
    episode_options = st.selectbox(
        "Episode Count",
        ["All", "Movie (1)", "Short (2-12)", "Standard (13-24)", "Long (25+)"]
    )

# ==================== FILTER FUNCTION ====================
def apply_filters(df):
    """Apply all selected filters to the dataframe"""
    filtered_df = df.copy()
    
    # Apply genre filter
    if selected_genres:
        filtered_df = filtered_df[
            filtered_df['genres'].apply(
                lambda x: any(genre in x for genre in selected_genres) if isinstance(x, list) else False
            )
        ]
    
    # Apply score filter
    filtered_df = filtered_df[
        (filtered_df['score'] >= score_range[0]) & 
        (filtered_df['score'] <= score_range[1])
    ]
    
    # Apply year filter
    filtered_df = filtered_df[
        (filtered_df['year'] >= year_range[0]) & 
        (filtered_df['year'] <= year_range[1])
    ]
    
    # Apply episode filter
    if episode_options == "Movie (1)":
        filtered_df = filtered_df[filtered_df['episodes'] == 1]
    elif episode_options == "Short (2-12)":
        filtered_df = filtered_df[(filtered_df['episodes'] >= 2) & (filtered_df['episodes'] <= 12)]
    elif episode_options == "Standard (13-24)":
        filtered_df = filtered_df[(filtered_df['episodes'] >= 13) & (filtered_df['episodes'] <= 24)]
    elif episode_options == "Long (25+)":
        filtered_df = filtered_df[filtered_df['episodes'] >= 25]
    
    return filtered_df

# ==================== HOME PAGE ====================
if page == "🏠 Home":
    st.markdown("<h1 class='main-header'>🎌 Anime Database Explorer</h1>", unsafe_allow_html=True)
    
    # Key metrics
    col1, col2, col3, col4 = st.columns(4)
    with col1:
        st.metric("Total Anime", f"{len(df):,}")
    with col2:
        st.metric("Average Score", f"{df['score'].mean():.2f}" if not pd.isna(df['score'].mean()) else "N/A")
    with col3:
        st.metric("Total Members", f"{df['members'].sum():,.0f}" if not pd.isna(df['members'].sum()) else "N/A")
    with col4:
        st.metric("Unique Genres", f"{len(all_genres)}")
    
    st.markdown("---")
    
    # Featured sections
    col1, col2 = st.columns(2)
    
    with col1:
        st.markdown("### ⭐ Top 10 Highest Rated")
        if 'score' in df.columns:
            top_rated = df.nlargest(10, 'score')[['title', 'score', 'genres', 'img_url']]
            for _, anime in top_rated.iterrows():
                with st.container():
                    cols = st.columns([1, 3])
                    with cols[0]:
                        st.image(anime['img_url'], width=80)
                    with cols[1]:
                        st.markdown(f"**{anime['title']}**")
                        st.markdown(f"Score: **{anime['score']:.2f}**")
                        if isinstance(anime['genres'], list):
                            st.markdown(", ".join(anime['genres'][:3]))
                    st.markdown("---")
    
    with col2:
        st.markdown("### 🔥 Most Popular")
        if 'popularity' in df.columns:
            most_popular = df.nsmallest(10, 'popularity')[['title', 'popularity', 'members', 'img_url']]
            for _, anime in most_popular.iterrows():
                with st.container():
                    cols = st.columns([1, 3])
                    with cols[0]:
                        st.image(anime['img_url'], width=80)
                    with cols[1]:
                        st.markdown(f"**{anime['title']}**")
                        st.markdown(f"Rank: #{int(anime['popularity'])} | Members: {anime['members']:,.0f}")
                    st.markdown("---")

# ==================== SEARCH PAGE ====================
elif page == "🔍 Search":
    st.markdown("<h1 class='main-header'>🔍 Search Anime</h1>", unsafe_allow_html=True)
    
    # Search bar
    search_query = st.text_input("Search by title", placeholder="Enter anime title...")
    
    # Apply filters
    filtered_df = apply_filters(df)
    
    if search_query and 'title' in filtered_df.columns:
        filtered_df = filtered_df[filtered_df['title'].str.contains(search_query, case=False, na=False)]
    
    st.markdown(f"### Found {len(filtered_df)} anime")
    
    # Pagination
    items_per_page = 20
    total_pages = max(1, len(filtered_df) // items_per_page + (1 if len(filtered_df) % items_per_page else 0))
    
    if total_pages > 1:
        page_num = st.number_input("Page", min_value=1, max_value=total_pages, value=1)
        start_idx = (page_num - 1) * items_per_page
        end_idx = min(start_idx + items_per_page, len(filtered_df))
        display_df = filtered_df.iloc[start_idx:end_idx]
    else:
        display_df = filtered_df
    
    # Display results
    for _, anime in display_df.iterrows():
        with st.container():
            col1, col2, col3 = st.columns([1, 3, 1])
            
            with col1:
                st.image(anime['img_url'], width=120)
            
            with col2:
                st.markdown(f"### [{anime['title']}]({anime['link']})")
                score_text = f"{anime['score']:.2f}" if not pd.isna(anime['score']) else "N/A"
                rank_text = f"#{anime['ranked']:.0f}" if not pd.isna(anime['ranked']) else "N/A"
                members_text = f"{anime['members']:,.0f}" if not pd.isna(anime['members']) else "N/A"
                st.markdown(f"**Score:** {score_text} | **Rank:** {rank_text} | **Members:** {members_text}")
                
                if isinstance(anime['genres'], list):
                    st.markdown("**Genres:** " + ", ".join(anime['genres']))
                
                episodes_text = f"{anime['episodes']:.0f}" if not pd.isna(anime['episodes']) else "N/A"
                st.markdown(f"**Episodes:** {episodes_text} | **Aired:** {anime.get('aired', 'N/A')}")
                
                if 'synopsis' in anime and pd.notna(anime['synopsis']):
                    with st.expander("Synopsis"):
                        synopsis = anime['synopsis']
                        st.write(synopsis[:500] + "..." if len(synopsis) > 500 else synopsis)
            
            with col3:
                if not pd.isna(anime['score']):
                    st.markdown(f"<div class='score-badge'>{anime['score']:.1f}</div>", unsafe_allow_html=True)
            
            st.markdown("---")

# ==================== STATISTICS PAGE ====================
elif page == "📊 Statistics":
    st.markdown("<h1 class='main-header'>📊 Anime Statistics</h1>", unsafe_allow_html=True)
    
    filtered_df = apply_filters(df)
    
    # Create tabs for different visualizations
    tab1, tab2, tab3, tab4 = st.tabs(["📈 Overview", "🎯 Genres", "📅 Timeline", "📊 Distributions"])
    
    with tab1:
        col1, col2 = st.columns(2)
        
        with col1:
            # Score distribution
            if 'score' in filtered_df.columns:
                fig = px.histogram(
                    filtered_df.dropna(subset=['score']), 
                    x='score', 
                    nbins=50,
                    title='Score Distribution',
                    labels={'score': 'Score', 'count': 'Number of Anime'},
                    color_discrete_sequence=['#ff6b6b']
                )
                fig.update_layout(showlegend=False)
                st.plotly_chart(fig, use_container_width=True)
        
        with col2:
            # Episodes distribution
            if 'episodes' in filtered_df.columns:
                ep_df = filtered_df[filtered_df['episodes'] < 100].dropna(subset=['episodes'])
                fig = px.histogram(
                    ep_df, 
                    x='episodes', 
                    nbins=50,
                    title='Episode Distribution (up to 100)',
                    labels={'episodes': 'Episodes', 'count': 'Number of Anime'},
                    color_discrete_sequence=['#4ecdc4']
                )
                fig.update_layout(showlegend=False)
                st.plotly_chart(fig, use_container_width=True)
        
        # Top 20 by members
        if 'members' in filtered_df.columns:
            top_members = filtered_df.nlargest(20, 'members')[['title', 'members']].dropna()
            fig = px.bar(
                top_members,
                x='members',
                y='title',
                orientation='h',
                title='Top 20 Anime by Members',
                labels={'members': 'Members', 'title': 'Anime Title'},
                color='members',
                color_continuous_scale='viridis'
            )
            st.plotly_chart(fig, use_container_width=True)
    
    with tab2:
        # Genre analysis
        genre_counts = {}
        for genres in filtered_df['genres'].dropna():
            if isinstance(genres, list):
                for genre in genres:
                    genre_counts[genre] = genre_counts.get(genre, 0) + 1
        
        if genre_counts:
            genre_df = pd.DataFrame(list(genre_counts.items()), columns=['Genre', 'Count']).sort_values('Count', ascending=False)
           
            col1, col2 = st.columns(2)
            
            with col1:
                fig = px.bar(
                    genre_df.head(15),
                    x='Count',
                    y='Genre',
                    orientation='h',
                    title='Top 15 Genres',
                    color='Count',
                    color_continuous_scale='viridis'
                )
                st.plotly_chart(fig, use_container_width=True)
            
            with col2:
                # Average score by genre
                genre_scores = []
                for genre in genre_df['Genre'].head(10):
                    scores = []
                    for _, anime in filtered_df.iterrows():
                        if isinstance(anime['genres'], list) and genre in anime['genres'] and not pd.isna(anime['score']):
                            scores.append(anime['score'])
                    if scores:
                        genre_scores.append({'Genre': genre, 'Avg Score': np.mean(scores)})
                
                if genre_scores:
                    score_df = pd.DataFrame(genre_scores).sort_values('Avg Score', ascending=False)
                    fig = px.bar(
                        score_df,
                        x='Avg Score',
                        y='Genre',
                        orientation='h',
                        title='Average Score by Genre',
                        color='Avg Score',
                        color_continuous_scale='plasma'
                    )
                    st.plotly_chart(fig, use_container_width=True)
    
    with tab3:
        # Yearly trends
        if 'year' in filtered_df.columns:
            yearly_stats = filtered_df.groupby('year').agg({
                'title': 'count',
                'score': 'mean',
                'members': 'sum'
            }).reset_index().dropna()
            
            col1, col2 = st.columns(2)
            
            with col1:
                fig = px.line(
                    yearly_stats,
                    x='year',
                    y='title',
                    title='Anime Released per Year',
                    labels={'year': 'Year', 'title': 'Number of Anime'},
                    markers=True
                )
                fig.update_traces(line_color='#ff6b6b')
                st.plotly_chart(fig, use_container_width=True)
            
            with col2:
                fig = px.line(
                    yearly_stats,
                    x='year',
                    y='score',
                    title='Average Score per Year',
                    labels={'year': 'Year', 'score': 'Average Score'},
                    markers=True
                )
                fig.update_traces(line_color='#4ecdc4')
                st.plotly_chart(fig, use_container_width=True)
    
    with tab4:
        col1, col2 = st.columns(2)
        
        with col1:
            # Score vs Members scatter
            if 'score' in filtered_df.columns and 'members' in filtered_df.columns:
                scatter_df = filtered_df.dropna(subset=['score', 'members']).sample(min(1000, len(filtered_df)))
                fig = px.scatter(
                    scatter_df,
                    x='score',
                    y='members',
                    title='Score vs Members (Sample of 1000)',
                    labels={'score': 'Score', 'members': 'Members'},
                    color='score',
                    color_continuous_scale='viridis',
                    hover_data=['title']
                )
                fig.update_traces(marker=dict(size=5))
                st.plotly_chart(fig, use_container_width=True)
        
        with col2:
            # Popularity distribution
            if 'popularity' in filtered_df.columns:
                fig = px.box(
                    filtered_df.dropna(subset=['popularity']),
                    y='popularity',
                    title='Popularity Distribution',
                    labels={'popularity': 'Popularity Rank'}
                )
                fig.update_traces(marker_color='#ff6b6b')
                st.plotly_chart(fig, use_container_width=True)

# ==================== RECOMMENDATIONS PAGE ====================
elif page == "🎯 Recommendations":
    st.markdown("<h1 class='main-header'>🎯 Get Recommendations</h1>", unsafe_allow_html=True)
    
    # Select base anime
    if 'title' in df.columns:
        anime_titles = df['title'].dropna().tolist()
        selected_anime = st.selectbox("Select an anime you like:", anime_titles)
        
        if selected_anime:
            # Get selected anime details
            selected_row = df[df['title'] == selected_anime].iloc[0]
            
            st.markdown(f"### Based on: {selected_anime}")
            
            col1, col2 = st.columns([1, 3])
            with col1:
                st.image(selected_row['img_url'], width=150)
            with col2:
                score_text = f"{selected_row['score']:.2f}" if not pd.isna(selected_row['score']) else "N/A"
                st.markdown(f"**Score:** {score_text}")
                if isinstance(selected_row['genres'], list):
                    st.markdown("**Genres:** " + ", ".join(selected_row['genres']))
            
            # Find similar anime
            selected_genres = set(selected_row['genres']) if isinstance(selected_row['genres'], list) else set()
            selected_score = selected_row['score'] if not pd.isna(selected_row['score']) else 0
            selected_year = selected_row['year'] if not pd.isna(selected_row['year']) else 2000
            
            def similarity_score(row):
                if row['title'] == selected_anime:
                    return 0
                
                score = 0
                # Genre similarity (50%)
                if isinstance(row['genres'], list) and selected_genres:
                    common_genres = len(set(row['genres']) & selected_genres)
                    total_genres = len(set(row['genres']) | selected_genres)
                    if total_genres > 0:
                        score += 50 * (common_genres / total_genres)
                
                # Score similarity (30%)
                if not pd.isna(row['score']) and selected_score > 0:
                    score_diff = abs(row['score'] - selected_score)
                    score += 30 * (1 - min(score_diff / 5, 1))
                
                # Year similarity (20%)
                if not pd.isna(row['year']) and selected_year > 0:
                    year_diff = abs(row['year'] - selected_year)
                    score += 20 * (1 - min(year_diff / 20, 1))
                
                return score
            
            # Calculate similarities
            df_copy = df.copy()
            df_copy['similarity'] = df_copy.apply(similarity_score, axis=1)
            
            # Get top recommendations
            recommendations = df_copy.nlargest(10, 'similarity')
            
            st.markdown("### Recommended Anime")
            
            for _, anime in recommendations.iterrows():
                with st.container():
                    cols = st.columns([1, 4])
                    with cols[0]:
                        st.image(anime['img_url'], width=80)
                    with cols[1]:
                        st.markdown(f"**[{anime['title']}]({anime['link']})**")
                        score_text = f"{anime['score']:.2f}" if not pd.isna(anime['score']) else "N/A"
                        st.markdown(f"Score: {score_text} | Match: {anime['similarity']:.1f}%")
                        if isinstance(anime['genres'], list):
                            st.markdown("Genres: " + ", ".join(anime['genres'][:5]))
                    st.markdown("---")
                    

# ==================== TOP RATED PAGE ====================
elif page == "⭐ Top Rated":
    st.markdown("<h1 class='main-header'>⭐ Top Rated Anime</h1>", unsafe_allow_html=True)
    
    # Filters for top rated
    col1, col2 = st.columns(2)
    with col1:
        min_members = st.number_input("Minimum members", min_value=0, value=50000, step=10000)
    with col2:
        top_n = st.selectbox("Number to show", [50, 100, 200, 500])
    
    # Filter and sort
    if 'members' in df.columns and 'score' in df.columns:
        top_anime = df[df['members'] >= min_members].nlargest(top_n, 'score')
        
        # Display as table
        display_cols = []
        if 'ranked' in df.columns:
            display_cols.append('ranked')
        display_cols.extend(['title', 'score', 'members', 'episodes', 'genres'])
        
        display_df = top_anime[[col for col in display_cols if col in top_anime.columns]].copy()
        
        # Format columns
        if 'members' in display_df.columns:
            display_df['members'] = display_df['members'].apply(lambda x: f"{x:,.0f}" if not pd.isna(x) else "N/A")
        if 'genres' in display_df.columns:
            display_df['genres'] = display_df['genres'].apply(lambda x: ", ".join(x) if isinstance(x, list) else "")
        if 'score' in display_df.columns:
            display_df['score'] = display_df['score'].apply(lambda x: f"{x:.2f}" if not pd.isna(x) else "N/A")
        
        st.dataframe(
            display_df,
            use_container_width=True
        )
        
        # Download button
        csv = display_df.to_csv(index=False).encode('utf-8')
        st.download_button(
            "📥 Download as CSV",
            csv,
            "top_anime.csv",
            "text/csv",
            key='download-csv'
        )
        # ==================== RATING PAGE ====================
elif page == "⭐ Rating":

    st.markdown("<h1 class='main-header'>⭐ Anime Rating</h1>", unsafe_allow_html=True)

    # 🔥 Get anime list from dataset
    if "title" in df.columns:
        anime_list = df["title"].dropna().unique()
    else:
        st.error("No 'title' column in dataset ❌")
        st.stop()

    # 🎬 Select anime from dataset
    anime_name = st.selectbox("🎬 Select Anime", anime_list)

    # ⭐ Rating slider
    rating = st.slider("Give Rating", 1, 10, 5)

    # 🎯 Feedback function
    def feedback(r):
        if r >= 9:
            return "😍🔥 Excellent / Masterpiece"
        elif r >= 7:
            return "😊👍 Good"
        elif r >= 5:
            return "😐 Average"
        else:
            return "😴👎 Bad"

    # ✅ Submit button
    if st.button("Submit Rating", key="submit_rating"):
        fb = feedback(rating)

        st.success(f"🎬 {anime_name}")
        st.write(f"⭐ Rating: {rating}/10")
        st.write(f"💬 {fb}")

        # Save rating
        st.session_state.ratings[anime_name] = rating

    # ================= SHOW RATINGS =================
    st.markdown("---")
    st.subheader("📊 Your Ratings")

    if st.session_state.ratings:
        for name, r in st.session_state.ratings.items():
            st.write(f"🎬 {name} → ⭐ {r}/10 ({feedback(r)})")
    else:
        st.info("No ratings yet")

# ==================== FOOTER ====================
st.markdown("---")
st.markdown(
    "<center>🎌 Made with Streamlit • Data from MyAnimeList</center>",
    unsafe_allow_html=True
    
)
