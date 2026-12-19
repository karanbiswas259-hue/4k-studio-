import os
import sqlite3


BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
FOLDER = os.path.join(BASE_DIR, "static", "4K")
DB_PATH = os.path.join(BASE_DIR, "wallpaper_data.db")


CATEGORY_PRIORITY = {
    "Cars": 1,
    "Game": 2,
    "Anime": 3,
    "Superheroes": 4,
    "Nature": 5,
    "Abstract": 6,
    "Live": 7,
}

IMAGE_EXTS = (".jpg", ".jpeg", ".png", ".webp")
VIDEO_EXTS = (".mp4", ".webm")


def classify(filename: str):
    base, ext = os.path.splitext(filename)
    ext_low = ext.lower()
    low = filename.lower()
    clean_title = base.replace("-", " ").replace("_", " ").strip().title()

    if ext_low in VIDEO_EXTS or "live" in low or "animated" in low:
        cat = "Live"
        title = clean_title
        media_type = "video" if ext_low in VIDEO_EXTS else "image"
    elif any(k in low for k in ["grand-theft-auto", "gta", "game", "arkheron"]):
        cat = "Game"
        title = "Arkheron Key Art" if "arkheron" in low else "Grand Theft Auto 6"
        media_type = "image"
    elif any(k in low for k in ["audi", "bmw", "mclaren", "ferrari", "cadillac", "porsche", "lamborghini"]):
        cat = "Cars"
        title = clean_title
        media_type = "image"
    elif any(k in low for k in ["zenitsu", "solo", "akaza", "goku", "roronoa", "zoro", "sanji", "gojo", "anime"]):
        cat = "Anime"
        title = clean_title
        media_type = "image"
    elif any(k in low for k in ["iron-man", "miles-morales", "spider", "moon-knight", "batman", "superhero"]):
        cat = "Superheroes"
        title = clean_title
        media_type = "image"
    elif any(k in low for k in ["fairy-glen", "sunrise", "mountain", "nature", "forest", "gargantua", "black-hole", "black_hole", "space"]):
        cat = "Nature"
        title = "Gargantua Black Hole" if "gargantua" in low else clean_title
        media_type = "image"
    else:
        cat = "Abstract"
        title = clean_title
        media_type = "image"

    tags = f"{title.lower()}, {cat.lower()}, {media_type}, 4k, live wallpaper"
    return title, cat, tags, media_type


def ensure_media_type_column(cur):
    cols = [row[1] for row in cur.execute("PRAGMA table_info(wallpapers)").fetchall()]
    if "media_type" not in cols:
        cur.execute("ALTER TABLE wallpapers ADD COLUMN media_type TEXT DEFAULT 'image'")


def rebuild_in_sequence():
    conn = sqlite3.connect(DB_PATH)
    cur = conn.cursor()
    ensure_media_type_column(cur)

    all_exts = IMAGE_EXTS + VIDEO_EXTS
    files = [
        f for f in os.listdir(FOLDER)
        if os.path.splitext(f)[1].lower() in all_exts
    ]

    sorted_files = sorted(
        files,
        key=lambda f: (CATEGORY_PRIORITY.get(classify(f)[1], 99), f.lower()),
    )

    cur.execute("DELETE FROM wallpapers")

    for f in sorted_files:
        title, cat, tags, media_type = classify(f)
        url = f"/static/4K/{f}"
        cur.execute(
            """
            INSERT INTO wallpapers (title, category, wallpaper_url, thumbnail_url, tags, media_type)
            VALUES (?, ?, ?, ?, ?, ?)
            """,
            (title, cat, url, url, tags, media_type),
        )

    conn.commit()
    total = cur.execute("SELECT COUNT(*) FROM wallpapers").fetchone()[0]
    live_count = cur.execute("SELECT COUNT(*) FROM wallpapers WHERE category = 'Live'").fetchone()[0]
    conn.close()
    print(f"Sequence sync complete! Total: {total} | Live wallpapers: {live_count}")


if __name__ == "__main__":
    rebuild_in_sequence()