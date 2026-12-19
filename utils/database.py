import sqlite3
from typing import List, Dict, Union, Optional
from config import get_config

cfg = get_config()

def get_db_connection() -> sqlite3.Connection:
    """Establishes and returns a connection to the SQLite database."""
    try:
        conn = sqlite3.connect(cfg.DATABASE_URI)
        conn.row_factory = sqlite3.Row
        return conn
    except sqlite3.Error as e:
        # In a real production app, this should be logged appropriately
        print(f"Error connecting to database: {e}")
        raise

def initialize_database() -> None:
    """Initializes the database schema if it does not exist."""
    schema = """
    CREATE TABLE IF NOT EXISTS wallpapers (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        title TEXT NOT NULL,
        category TEXT NOT NULL,
        wallpaper_url TEXT NOT NULL,
        thumbnail_url TEXT NOT NULL,
        tags TEXT
    );
    """
    conn = get_db_connection()
    try:
        with conn:
            conn.executescript(schema)
    except sqlite3.Error as e:
        print(f"Error initializing database: {e}")
        raise
    finally:
        conn.close()

def get_all_wallpapers() -> List[Dict[str, Union[int, str]]]:
    """Retrieves all wallpapers from the database."""
    conn = get_db_connection()
    try:
        cursor = conn.cursor()
        cursor.execute("SELECT * FROM wallpapers")
        rows = cursor.fetchall()
        return [dict(row) for row in rows]
    except sqlite3.Error as e:
        print(f"Error fetching wallpapers: {e}")
        return []
    finally:
        conn.close()

def search_wallpapers(query: Optional[str] = None, category: Optional[str] = None) -> List[Dict[str, Union[int, str]]]:
    """
    Searches wallpapers based on a query (title or tags) and/or category.
    
    Args:
        query: Search term for title or tags.
        category: Filter by specific category.
        
    Returns:
        List of dictionaries representing wallpaper records.
    """
    conn = get_db_connection()
    results = []
    try:
        cursor = conn.cursor()
        sql = "SELECT * FROM wallpapers WHERE 1=1"
        parameters = []
        
        if category and category != 'All':
            sql += " AND category = ?"
            parameters.append(category)
            
        if query:
            sql += " AND (title LIKE ? OR tags LIKE ?)"
            search_pattern = f"%{query}%"
            parameters.extend([search_pattern, search_pattern])
            
        cursor.execute(sql, parameters)
        rows = cursor.fetchall()
        results = [dict(row) for row in rows]
    except sqlite3.Error as e:
        print(f"Error searching wallpapers: {e}")
    finally:
        conn.close()
    return results

def get_categories() -> List[str]:
    """Retrieves unique categories from the database."""
    conn = get_db_connection()
    try:
        cursor = conn.cursor()
        cursor.execute("SELECT DISTINCT category FROM wallpapers ORDER BY category")
        rows = cursor.fetchall()
        return [row['category'] for row in rows]
    except sqlite3.Error as e:
        print(f"Error fetching categories: {e}")
        return []
    finally:
        conn.close()

if __name__ == "__main__":
    # Initialize database when this script is run directly
    print("Initializing database...")
    initialize_database()
    print("Database initialized.")