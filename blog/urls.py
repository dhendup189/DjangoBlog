from django.urls import path
from . import views

urlpatterns = [
    path('', views.HomeView.as_view(), name='home'),

    path(
        'register/',
        views.register_view,
        name='register'
    ),

    path(
        'post/new/',
        views.PostCreateView.as_view(),
        name='post_create'
    ),

    path(
        'post/<slug:slug>/',
        views.PostDetailView.as_view(),
        name='post_detail'
    ),

    path(
        'post/<slug:slug>/comment/',
        views.add_comment,
        name='add_comment'
    ),
]