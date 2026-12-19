import os
from flask import Flask, render_template, request, Response, send_from_directory
from typing import List, Dict, Union, Any
from config import get_config
from utils.database import initialize_database, get_all_wallpapers, search_wallpapers

app = Flask(__name__, template_folder=".")
cfg = get_config()
app.config.from_object(cfg)

# Ensure database is initialized on startup
with app.app_context():
    initialize_database()

@app.route('/')
def index() -> str:
    """
    Renders the homepage with the wallpaper grid.
    Handles optional filtering by query search term and category.
    """
    query: Union[str, None] = request.args.get('query')
    category: Union[str, None] = request.args.get('category')

    if query or category:
        wallpapers: List[Dict[str, Union[int, str]]] = search_wallpapers(query=query, category=category)
    else:
        wallpapers: List[Dict[str, Union[int, str]]] = get_all_wallpapers()

    # Define available categories for the filter sidebar/menu
    available_categories: List[str] = ['Cars', 'Game', 'Anime', 'Superheroes', 'Nature', 'Abstract', 'Live']
    return render_template(
        'index.html',
        wallpapers=wallpapers,
        current_query=query,
        current_category=category,
        categories=available_categories,
        site_title="Ultimate 4K Wallpapers"
    )
@app.route("/download/<int:wallpaper_id>")
def download_wallpaper(wallpaper_id: int):
    wallpapers = get_all_wallpapers()
    for wp in wallpapers:
        if wp.get("id") == wallpaper_id:
            rel_path = (wp.get("wallpaper_url") or "").lstrip("/")
            if rel_path.startswith("static/"):
                rel_path = rel_path[len("static/") :]
            directory = os.path.join(app.root_path, "static", os.path.dirname(rel_path))
            filename = os.path.basename(rel_path)
            return send_from_directory(directory, filename, as_attachment=True)
    return "Wallpaper not found", 404
import os

if __name__ == "__main__":
    debug_mode = os.environ.get("FLASK_DEBUG", "0") == "1"
    port = int(os.environ.get("PORT", 5000))
    app.run(host="0.0.0.0", port=port, debug=debug_mode)
