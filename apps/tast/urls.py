from django.urls import path
from . import views

urlpatterns = [
    path("", views.comment_list, name="comments_list"),        
    path("<int:pk>/", views.comment_detail, name="comments_detail"), 
]
