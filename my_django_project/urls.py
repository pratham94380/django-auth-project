from django.contrib import admin
from django.urls import path, include

urlpatterns = [
    # This line includes all the URLs from the 'accounts' app at the root of your project.
    path('', include('accounts.urls')),

    # This is for the built-in Django admin interface.
    path('admin/', admin.site.urls),
]
