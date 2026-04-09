# anime_data.py - Anime Database

anime_data = [
    {
        "uid": "1",
        "title": "Fullmetal Alchemist: Brotherhood",
        "synopsis": "Two brothers search for a Philosopher's Stone to restore their bodies after a failed alchemy experiment.",
        "genre": "['Action', 'Adventure', 'Drama', 'Fantasy', 'Magic', 'Military']",
        "score": "9.23",
        "members": "1615084",
        "img_url": "https://cdn.myanimelist.net/images/anime/1223/96541.jpg",
        "year": 2009,
        "studio": "Bones"
    },
    {
        "uid": "2",
        "title": "Haikyuu!! Second Season",
        "synopsis": "The Karasuno volleyball team aims to conquer the Spring Tournament with new strategies and rivals.",
        "genre": "['Comedy', 'Sports', 'Drama', 'School', 'Shounen']",
        "score": "8.82",
        "members": "489888",
        "img_url": "https://cdn.myanimelist.net/images/anime/9/76662.jpg",
        "year": 2015,
        "studio": "Production I.G"
    },
    {
        "uid": "3",
        "title": "Shigatsu wa Kimi no Uso",
        "synopsis": "A piano prodigy meets a violinist who changes his life after his mother's death.",
        "genre": "['Drama', 'Music', 'Romance', 'School', 'Shounen']",
        "score": "8.83",
        "members": "995473",
        "img_url": "https://cdn.myanimelist.net/images/anime/3/67177.jpg",
        "year": 2014,
        "studio": "A-1 Pictures"
    },
    {
        "uid": "4",
        "title": "Made in Abyss",
        "synopsis": "A girl and her robot companion explore a vast chasm filled with mysteries and dangers.",
        "genre": "['Sci-Fi', 'Adventure', 'Mystery', 'Drama', 'Fantasy']",
        "score": "8.83",
        "members": "581663",
        "img_url": "https://cdn.myanimelist.net/images/anime/6/86733.jpg",
        "year": 2017,
        "studio": "Kinema Citrus"
    },
    {
        "uid": "5",
        "title": "Mob Psycho 100 II",
        "synopsis": "A psychic boy navigates his powers and relationships while facing supernatural threats.",
        "genre": "['Action', 'Comedy', 'Supernatural', 'Slice of Life']",
        "score": "8.89",
        "members": "442310",
        "img_url": "https://cdn.myanimelist.net/images/anime/1918/96303.jpg",
        "year": 2019,
        "studio": "Bones"
    },
    {
        "uid": "6",
        "title": "Sen to Chihiro no Kamikakushi",
        "synopsis": "A young girl enters the spirit world and must work to save her parents and return home.",
        "genre": "['Adventure', 'Supernatural', 'Drama', 'Fantasy']",
        "score": "8.9",
        "members": "913212",
        "img_url": "https://cdn.myanimelist.net/images/anime/6/79597.jpg",
        "year": 2001,
        "studio": "Studio Ghibli"
    },
    {
        "uid": "7",
        "title": "Kimetsu no Yaiba",
        "synopsis": "A young boy becomes a demon slayer to avenge his family and cure his demon-turned sister.",
        "genre": "['Action', 'Demons', 'Historical', 'Supernatural', 'Shounen']",
        "score": "8.92",
        "members": "575037",
        "img_url": "https://cdn.myanimelist.net/images/anime/1286/99889.jpg",
        "year": 2019,
        "studio": "ufotable"
    },
    {
        "uid": "8",
        "title": "Code Geass: Hangyaku no Lelouch R2",
        "synopsis": "Lelouch continues his quest to defeat the Britannian Empire and create a better world.",
        "genre": "['Action', 'Military', 'Sci-Fi', 'Super Power', 'Drama', 'Mecha']",
        "score": "8.93",
        "members": "992196",
        "img_url": "https://cdn.myanimelist.net/images/anime/4/9391.jpg",
        "year": 2008,
        "studio": "Sunrise"
    },
    {
        "uid": "9",
        "title": "Steins;Gate",
        "synopsis": "A group of friends accidentally discover time travel and must face the consequences.",
        "genre": "['Sci-Fi', 'Thriller', 'Drama', 'Psychological']",
        "score": "9.11",
        "members": "1331710",
        "img_url": "https://cdn.myanimelist.net/images/anime/5/73199.jpg",
        "year": 2011,
        "studio": "White Fox"
    },
    {
        "uid": "10",
        "title": "Attack on Titan",
        "synopsis": "Humanity fights for survival against giant humanoid creatures called Titans.",
        "genre": "['Action', 'Drama', 'Fantasy', 'Military', 'Mystery', 'Shounen']",
        "score": "8.55",
        "members": "1754979",
        "img_url": "https://cdn.myanimelist.net/images/anime/10/47347.jpg",
        "year": 2013,
        "studio": "Wit Studio"
    }
]

# Mock users for collaborative filtering
mock_users = {
    'admin': {'preferences': ['Action', 'Adventure', 'Drama', 'Fantasy'], 'ratings': {}},
    'anime_fan': {'preferences': ['Action', 'Sports', 'Comedy'], 'ratings': {'1': 5, '2': 5, '5': 4}},
    'drama_lover': {'preferences': ['Drama', 'Romance', 'Music'], 'ratings': {'3': 5, '6': 5, '7': 4}},
    'scifi_fan': {'preferences': ['Sci-Fi', 'Mystery', 'Psychological'], 'ratings': {'4': 5, '9': 5, '10': 4}}
}

def get_all_genres():
    """Get all unique genres from anime data"""
    genres = set()
    for anime in anime_data:
        try:
            genre_list = eval(anime['genre'])
            for genre in genre_list:
                genres.add(genre)
        except:
            pass
    return sorted(list(genres))