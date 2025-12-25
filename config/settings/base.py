import os
from pathlib import Path

import sentry_sdk
from sentry_sdk.integrations.django import DjangoIntegration

from django.contrib.messages import constants as messages
from django_school_management.accounts.constants import AccountURLConstants

######################## Django Core & Custom Configs ########################
##############################################################################

BASE_DIR = Path(__file__).parent.parent.parent

# Replace this with your actual secret key
SECRET_KEY = 'your-secret-key-here-make-it-long-and-random'

# Set to False in production
DEBUG = True

# Replace with your admin URL or keep as 'admin'
DJANGO_ADMIN_URL = 'admin'

# ---------------- INSTALLED APPS ----------------
DEFAULT_APPS = [
    'django_school_management.accounts.apps.AccountsConfig',
    'django.contrib.admin',
    'django.contrib.auth',
    'django.contrib.contenttypes',
    'django.contrib.sessions',
    'django.contrib.messages',
    'django.contrib.staticfiles',
    'django.contrib.sites',
]

LOCAL_APPS = [
    'django_school_management.students.apps.StudentsConfig',
    'django_school_management.teachers.apps.TeachersConfig',
    'django_school_management.result.apps.ResultConfig',
    'django_school_management.academics.apps.AcademicsConfig',
    'django_school_management.pages.apps.PagesConfig',
    'django_school_management.articles.apps.ArticlesConfig',
    'django_school_management.institute.apps.InstituteConfig',
    'django_school_management.payments.apps.PaymentsConfig',
    'django_school_management.notices.apps.NoticesConfig',
]

THIRD_PARTY_APPS = [
    'rest_framework',
    'corsheaders',
    'crispy_forms',
    'crispy_bootstrap4',
    'rolepermissions',
    'taggit',
    'django_extensions',
    'django_filters',
    'allauth',
    'allauth.account',
    'allauth.socialaccount',
    'ckeditor',
    'ckeditor_uploader',
    'mptt',
    'widget_tweaks',
    'django_social_share',
    'django_countries',
    'import_export',
    'django_tables2',
    'bootstrap4',
    'django_file_form',
    'tinymce',
]

INSTALLED_APPS = DEFAULT_APPS + LOCAL_APPS + THIRD_PARTY_APPS
SITE_ID = 1
DEFAULT_AUTO_FIELD = "django.db.models.BigAutoField"

# ---------------- MIDDLEWARE ----------------
MIDDLEWARE = [
    'django.middleware.security.SecurityMiddleware',
    'whitenoise.middleware.WhiteNoiseMiddleware',
    'django.contrib.sessions.middleware.SessionMiddleware',
    'corsheaders.middleware.CorsMiddleware',
    'django.middleware.common.CommonMiddleware',
    'django.middleware.csrf.CsrfViewMiddleware',
    'django.contrib.auth.middleware.AuthenticationMiddleware',
     "allauth.account.middleware.AccountMiddleware",
    'django.contrib.messages.middleware.MessageMiddleware',
    'django.middleware.clickjacking.XFrameOptionsMiddleware',
]

ROOT_URLCONF = 'config.urls'

TEMPLATES = [
    {
        "BACKEND": "django.template.backends.django.DjangoTemplates",
        "DIRS": [str(BASE_DIR / "templates")],
        "APP_DIRS": True,
        "OPTIONS": {
            "context_processors": [
                "django.template.context_processors.debug",
                "django.template.context_processors.request",
                "django.contrib.auth.context_processors.auth",
                "django.contrib.messages.context_processors.messages",
                "context_processors.attach_resources.attach_institute_data_ctx_processor",
                "context_processors.attach_resources.attach_urls_for_common_templates",
                "context_processors.attach_resources.attach_dashboard_menu_items",
            ],
        },
    },
]

WSGI_APPLICATION = 'config.wsgi.application'

# ---------------- DATABASE ----------------
DATABASES = {
    'default': {
        'ENGINE': 'django.db.backends.postgresql',
        'NAME': 'ATUiCampus',
        'USER': 'postgres',
        'PASSWORD': 'phenyl',
        'HOST': 'localhost',
        'PORT': 5432,
    }
}



"""import dj_database_url

DATABASES = {
    'default': dj_database_url.config(
        default='postgresql://sms_44p3_user:3XRHdsx0x5ddy9dmsTS42FtDHRMtZ2nn@dpg-d35s3ljipnbc739oan5g-a.oregon-postgres.render.com/sms_44p3',
        conn_max_age=600,
        ssl_require=True
    )
}"""

CACHES = {
    "default": {
        "BACKEND": "django_redis.cache.RedisCache",
        "LOCATION": "redis://127.0.0.1:6379/1",
        "OPTIONS": {
            "CLIENT_CLASS": "django_redis.client.DefaultClient",
        }
    }
}


SESSION_ENGINE = 'django.contrib.sessions.backends.db'

# ---------------- PASSWORD VALIDATION ----------------
AUTH_PASSWORD_VALIDATORS = [
    {
        'NAME': 'django.contrib.auth.password_validation.NumericPasswordValidator',
    },
]

AUTH_USER_MODEL = 'accounts.User'

AUTHENTICATION_BACKENDS = [
    'allauth.account.auth_backends.AuthenticationBackend',
    'django.contrib.auth.backends.ModelBackend',
]

ACCOUNT_AUTHENTICATION_METHOD = "email"
ACCOUNT_EMAIL_REQUIRED = True

# ---------------- INTERNATIONALIZATION ----------------
LANGUAGE_CODE = 'en-us'
TIME_ZONE = 'UTC'
USE_I18N = True
USE_L10N = True
USE_TZ = True

# ---------------- STATIC & MEDIA ----------------
STATIC_ROOT = str(BASE_DIR / 'staticfiles')
STATIC_URL = '/static/'
STATICFILES_DIRS = [str(BASE_DIR / 'static')]

MEDIA_ROOT = str(BASE_DIR / 'media')
MEDIA_URL = '/media/'

MESSAGE_TAGS = {
    messages.DEBUG: 'alert-info',
    messages.INFO: 'alert-info',
    messages.SUCCESS: 'alert-success',
    messages.WARNING: 'alert-warning',
    messages.ERROR: 'alert-danger'
}

# ---------------- EMAIL ----------------
EMAIL_BACKEND = 'django.core.mail.backends.smtp.EmailBackend'
EMAIL_USE_TLS = True
EMAIL_HOST = 'smtp.gmail.com'
EMAIL_PORT = 587
EMAIL_HOST_USER = 'your-email@gmail.com'
EMAIL_HOST_PASSWORD = 'your-email-password'

# ---------------- LOGIN/LOGOUT ----------------
LOGIN_REDIRECT_URL = AccountURLConstants.profile_complete
LOGOUT_REDIRECT_URL = 'account_login'
LOGIN_URL = AccountURLConstants.profile_complete
LOGOUT_URL = 'account_logout'

# ---------------- REST FRAMEWORK & CORS ----------------
REST_FRAMEWORK = {
    'DEFAULT_PERMISSION_CLASSES': [
        'rest_framework.permissions.DjangoModelPermissionsOrAnonReadOnly'
    ]
}
CORS_ALLOW_ALL_ORIGINS = True

# ---------------- SENTRY ----------------
USE_SENTRY = False
if USE_SENTRY:
    sentry_sdk.init(
        dsn='your-sentry-dsn-here',
        integrations=[DjangoIntegration()],
        traces_sample_rate=1.0,
        send_default_pii=True,
        debug=True
    )

# ---------------- ROLEPERMISSIONS ----------------
ROLEPERMISSIONS_MODULE = 'django_school_management.academics.roles'

# ---------------- CRISPY ----------------
CRISPY_TEMPLATE_PACK = 'bootstrap4'

# ---------------- CKEDITOR ----------------
CKEDITOR_UPLOAD_PATH = 'ck-uploads/'
CKEDITOR_IMAGE_BACKEND = 'pillow'
CKEDITOR_ALLOW_NONIMAGE_FILES = False
CKEDITOR_CONFIGS = {
    'default': {
        'toolbar': 'full',
        'extraPlugins': ['codesnippet', 'markdown'],
        'width': '100%',
    },
}

ACCOUNT_EMAIL_VERIFICATION = 'none'
TAGGIT_CASE_INSENSITIVE = True

# =========================== PAYMENTS ===========================
USE_PAYMENT_OPTIONS = True
if USE_PAYMENT_OPTIONS:
    BRAINTREE_MERCHANT_ID = 'your_braintree_merchant_id'
    BRAINTREE_PUBLIC_KEY = 'your_braintree_public_key'
    BRAINTREE_PRIVATE_KEY = 'your_braintree_private_key'

    # SSLCommerz sandbox credentials
    STORE_ID = 'sandbox_store_id'
    STORE_PASS = 'sandbox_store_password'
    SSL_ISSANDBOX = True

# =========================== CELERY CONFIG ===========================
USE_CELERY_REDIS = False  # Set True if you want Redis
if USE_CELERY_REDIS:
    CELERY_BROKER_URL = 'redis://127.0.0.1:6379/0'
    CELERY_RESULT_BACKEND = 'redis://127.0.0.1:6379/0'
    CELERY_ACCEPT_CONTENT = ['application/json']
    CELERY_TASK_SERIALIZER = 'json'
    CELERY_RESULT_SERIALIZER = 'json'
    CELERY_TIMEZONE = 'Asia/Dhaka'
else:
    # Run tasks synchronously to avoid broker errors in development
    CELERY_TASK_ALWAYS_EAGER = True

# =========================== MAILCHIMP ===========================
USE_MAILCHIMP = False
if USE_MAILCHIMP:
    MAILCHIMP_API_KEY = 'your_mailchimp_api_key'
    MAILCHIMP_DATA_CENTER = 'your_mailchimp_data_center'
    MAILCHIMP_LIST_ID = 'your_mailchimp_list_id'

# =========================== TINYMCE ===========================
TINYMCE_DEFAULT_CONFIG = {
    "theme": "silver",
    "height": 500,
    "menubar": False,
    "plugins": "advlist,autolink,lists,link,image,charmap,print,preview,anchor,"
               "searchreplace,visualblocks,code,fullscreen,insertdatetime,media,table,paste,"
               "code,help,wordcount",
    "toolbar": "undo redo | formatselect | "
               "bold italic backcolor | alignleft aligncenter "
               "alignright alignjustify | bullist numlist outdent indent | "
               "removeformat | help",
}
