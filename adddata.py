import os
import sqlite3

db_path = "wallpaper_data.db"  # agar utils/wallpaper_data.db hai to path update karein

live_wallpapers = [
    ("Anime Girl Next To Car", "Live", "/static/4K/anime-girl-next-to-car.mp4"),
    ("Formula 1 Red Bull Car", "Live", "/static/4K/formula-1-red-bull-car.mp4"),
    ("Phrolova Beyond The Wind", "Live", "/static/4K/phrolova-beyond-the-wind.mp4"),
    ("Evelyn", "Live", "/static/4K/evelyn.mp4"),
    ("Celestial Veil", "Live", "/static/4K/celestial-veil.mp4"),
    ("Black Background With Goku Dragon Ball Z", "Live", "/static/4K/black-background-with-goku-dragon-ball-z.mp4"),
    ("Dark Queen", "Live", "/static/4K/dark-queen.mp4"),
    ("Dragons Eye", "Live", "/static/4K/dragons-eye.mp4"),
    ("Falling In Universe", "Live", "/static/4K/falling-in-universe.mp4"),
    ("Itachi Silhouette In Front Of The Red Moon", "Live", "/static/4K/itachi-silhouette-in-front-of-the-red-moon.mp4"),
]

if not os.path.exists(db_path):
    print(f"DB nahi mili: {db_path}")
else:
    with sqlite3.connect(db_path) as conn:
        cursor = conn.cursor()
        # Table columns check karein: agar wallpaper_url / thumbnail_url / category columns hain
        for title, category, url in live_wallpapers:
            cursor.execute("SELECT id FROM wallpapers WHERE title = ?", (title,))
            row = cursor.fetchone()
            if row:
                cursor.execute(
                    """
                    UPDATE wallpapers
                    SET category = ?, wallpaper_url = ?, thumbnail_url = ?
                    WHERE id = ?
                    """,
                    (category, url, url, row[0]),
                )
            else:
                cursor.execute(
                    """
                    INSERT INTO wallpapers (title, category, wallpaper_url, thumbnail_url)
                    VALUES (?, ?, ?, ?)
                    """,
                    (title, category, url, url),
                )
        conn.commit()
    print(f"{len(live_wallpapers)} live wallpapers sync ho gaye!")
