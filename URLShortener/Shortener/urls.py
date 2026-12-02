from django.urls import path
from .views import URLview, most_accessed_urls

urlpatterns = [
    path('shorten/', URLview.as_view(), name='shorten_url'),
    path('retrieve/', URLview.as_view(), name='retrieve_url'),
    path('urls/<str:short_url>/', URLview.as_view(), name='url_detail'),
    path('most_accessed/', most_accessed_urls, name='most_accessed_urls'),
]