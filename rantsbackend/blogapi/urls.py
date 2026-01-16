from django.urls import path
from . import views

urlpatterns = [
    path("posts/", views.PostListCreate.as_view(), name='post-list-create'),
    path("allposts/", views.AllPosts, name='allposts'),
    path("posts/delete/<int:pk>", views.DeletePost.as_view(), name='delete-post'),
    path('logout/', views.Logout, name='logout'),

]