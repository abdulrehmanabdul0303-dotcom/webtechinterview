import os
import django

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'config.settings')
django.setup()

try:
    print("Importing accounts.views...")
    import accounts.views
    print("Success accounts.views")

    print("Importing tasks.views...")
    import tasks.views
    print("Success tasks.views")
    
    print("Importing config.urls...")
    import config.urls
    print("Success config.urls")

except Exception as e:
    import traceback
    traceback.print_exc()
