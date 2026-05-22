from django.urls import path
from . import views

urlpatterns = [
    path('', views.home_view, name='home'),

    path('news/', views.news_view, name='news'),
    path('news/<path:invalid_path>/', views.news_view, name='news_invalid'),

    path('management/', views.management_view, name='management'),
    path('management/<path:invalid_path>/', views.management_view, name='management_invalid'),

    path('facts/', views.facts_view, name='facts'),
    path('facts/<path:invalid_path>/', views.facts_view, name='facts_invalid'),

    path('contacts/', views.contacts_view, name='contacts'),
    path('contacts/<path:invalid_path>/', views.contacts_view, name='contacts_invalid'),

    path('history/', views.history_main_view, name='history_main'),
    path('history/people/', views.history_people_view, name='history_people'),
    path('history/people/<path:invalid_path>/', views.history_people_view, name='history_people_invalid'),
    path('history/photos/', views.history_photos_view, name='history_photos'),
    path('history/photos/<path:invalid_path>/', views.history_photos_view, name='history_photos_invalid'),
    path('history/<path:invalid_path>/', views.history_main_view, name='history_main_invalid'),
]
