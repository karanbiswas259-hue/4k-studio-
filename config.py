import os

class Config:
    """Base configuration settings for the application."""
    SECRET_KEY: str = os.environ.get('SECRET_KEY', 'you-will-never-guess')
    WALLPAPER_UPLOAD_FOLDER: str = os.path.join('static', 'wallpapers')
    THUMBNAIL_UPLOAD_FOLDER: str = os.path.join('static', 'thumbnails')
    DATABASE_URI: str = os.environ.get('DATABASE_URL', 'wallpaper_data.db')

class DevelopmentConfig(Config):
    """Development application configuration."""
    DEBUG: bool = True

class ProductionConfig(Config):
    """Production application configuration."""
    DEBUG: bool = False

def get_config() -> type[Config]:
    """Returns the configuration class based on the environment."""
    env = os.environ.get('FLASK_ENV', 'development')
    if env == 'production':
        return ProductionConfig
    return DevelopmentConfig