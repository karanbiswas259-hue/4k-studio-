import sqlite3

db_path = "wallpaper_data.db"
correct_path = "/static/4K/solo-leveling-3840x2160-26864.jpg"  # extension (.jpg/.png) exact rakhein

with sqlite3.connect(db_path) as conn:
    cursor = conn.cursor()
    cursor.execute(
        """
        UPDATE wallpapers
        SET wallpaper_url = ?, thumbnail_url = ?
        WHERE title = ?
        """,
        (correct_path, correct_path, "Solo Leveling"),
    )
    conn.commit()
    print("Path update ho gaya!")