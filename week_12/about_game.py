import sqlite3


def get_all_games():
    with sqlite3.connect("TopGamesDB.db") as conn: 
        cursor = conn.cursor()
        cursor.execute("""
            SELECT id, name, releaseyear
            FROM Game
            ORDER BY releaseyear""")
        
        return cursor.fetchall()

games = get_all_games()

for game in games:
    print(f"Game: {game[1]} ")




def get_games_with_genres():
    with sqlite3.connect("week_12/db/TopGamesDB.db") as conn: 
        cursor = conn.cursor()
        cursor.execute("""
            SELECT Game.name, Genre.name
            FROM Game
            JOIN GenreInGame ON Game.id = GenreInGame.gameId
            JOIN Genre ON Genre.id = GenreInGame.genreId
            ORDER BY Game.name, Genre.name;""")
        
        return cursor.fetchall()




def search_games(keyword):

    with sqlite3.connect("week_12/db/TopGamesDB.db") as conn: 
        cursor = conn.cursor()


        keyword_lower = keyword.lower()    
        cursor.execute("""
            SELECT id, name, releaseyear
            FROM Game
            WHERE LOWER(name) LIKE ?
            ORDER BY name;
         """, (f"%{keyword_lower}%",))

        return cursor.fetchall()


games = search_games("witch")

for game in games:
    print(game) 