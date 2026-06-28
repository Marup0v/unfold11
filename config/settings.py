import os
from pathlib import Path

# Loyihaning asosiy papkasi
BASE_DIR = Path(__file__).resolve().parent.parent

SECRET_KEY = 'django-insecure-your-secret-key-here'

# Ishlab chiqish rejimi yoqilgan
DEBUG = True
ALLOWED_HOSTS = ['*']

INSTALLED_APPS = [
    # Django Unfold har doim eng tepada turishi shart!
    "unfold",
    "unfold.contrib.forms",
    
    "django.contrib.admin",
    "django.contrib.auth",
    "django.contrib.contenttypes",
    "django.contrib.sessions",
    "django.contrib.messages",
    "django.contrib.staticfiles",
    
    # Sizning ilovangiz
    "main", 
]

MIDDLEWARE = [
    'django.middleware.security.SecurityMiddleware',
    'django.contrib.sessions.middleware.SessionMiddleware',
    'django.middleware.common.CommonMiddleware',
    'django.middleware.csrf.CsrfViewMiddleware',
    'django.contrib.auth.middleware.AuthenticationMiddleware',
    'django.contrib.messages.middleware.MessageMiddleware',
    'django.middleware.clickjacking.XFrameOptionsMiddleware',
]

ROOT_URLCONF = 'config.urls'

TEMPLATES = [
    {
        'BACKEND': 'django.template.backends.django.DjangoTemplates',
        'DIRS': [BASE_DIR / 'templates'],
        'APP_DIRS': True,
        'OPTIONS': {
            'context_processors': [
                'django.template.context_processors.debug',
                'django.template.context_processors.request',
                'django.contrib.auth.context_processors.auth',
                'django.contrib.messages.context_processors.messages',
            ],
        },
    },
]

WSGI_APPLICATION = 'config.wsgi.application'

DATABASES = {
    'default': {
        'ENGINE': 'django.db.backends.sqlite3',
        'NAME': BASE_DIR / 'db.sqlite3',
    }
}

AUTH_PASSWORD_VALIDATORS = [
    {'NAME': 'django.contrib.auth.password_validation.UserAttributeSimilarityValidator'},
    {'NAME': 'django.contrib.auth.password_validation.MinimumLengthValidator'},
    {'NAME': 'django.contrib.auth.password_validation.CommonPasswordValidator'},
    {'NAME': 'django.contrib.auth.password_validation.NumericPasswordValidator'},
]

LANGUAGE_CODE = 'uz-uz'
TIME_ZONE = 'Asia/Tashkent'
USE_I18N = True
USE_TZ = True

STATIC_URL = 'static/'
DEFAULT_AUTO_FIELD = 'django.db.models.BigAutoField'

# -------------------------------------------------------------------------
# DJANGO UNFOLD CONFIGURATION (100% Xatosiz va xavfsiz navigatsiya tizimi)
# -------------------------------------------------------------------------
UNFOLD = {
    "SIDEBAR": {
        "show_search": True,
        "show_all_applications": False, 
        "navigation": [
            {
                "title": "Foydalanuvchilar",
                "icon": "group",
                "items": [
                    {
                        "title": "Guruhlar",
                        "link": "admin:auth_group_changelist",
                        "icon": "manage_accounts",
                    },
                    {
                        "title": "Foydalanuvchilar",
                        "link": "admin:auth_user_changelist",
                        "icon": "person",
                    },
                ],
            },
            {
                "title": "Asosiy bo'lim",
                "icon": "book_5",
                "separator": True,
                "items": [
                    {
                        "title": "Kategoriyalar",
                        "link": "admin:main_category_changelist",
                        "icon": "category",
                    },
                    {
                        "title": "Kitoblar",
                        "link": "admin:main_book_changelist",
                        "icon": "auto_stories",
                    },
                    {
                        "title": "Maqolalar",
                        "link": "admin:main_maqola_changelist",
                        "icon": "description",
                    },
                ],
            },
        ],
    },
}