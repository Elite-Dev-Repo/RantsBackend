from django.shortcuts import render, redirect
from rest_framework.decorators import api_view
from rest_framework.response import Response
from rest_framework import generics
from .serializers import UserSerializer, PostSerializer
from rest_framework.permissions import IsAuthenticated, AllowAny
from django.contrib.auth.models import User
from .models import Post
from django.contrib.auth import logout
# Create your views here.

class CreateUserView(generics.CreateAPIView):
    queryset = User.objects.all()
    serializer_class = UserSerializer
    permission_classes = (AllowAny,)


class PostListCreate(generics.ListCreateAPIView):
    queryset = Post.objects.all()
    serializer_class = PostSerializer
    permission_classes = (IsAuthenticated,)

    def get_queryset(self):
        user = self.request.user
        user_posts = Post.objects.filter(user=user)
        return user_posts

    def perform_create(self, serializer):
        if serializer.is_valid():
            serializer.save(user=self.request.user)
        else:
            print(serializer.errors)


class DeletePost(generics.DestroyAPIView):
    queryset = Post.objects.all()
    serializer_class = PostSerializer
    permission_classes = (IsAuthenticated,)

    def get_queryset(self):
        user = self.request.user
        user_posts = Post.objects.filter(user=user)
        return user_posts


@api_view(['GET', 'POST'])
def Logout(request):
    logout(request)
    # If you want to redirect, make sure 'login' exists in urls.py
    # Otherwise, return a JSON response:
    return Response({"message": "Logged out"}, status=status.HTTP_200_OK)

@api_view(['GET'])
def AllPosts(request):
    posts = Post.objects.all()
    # You must serialize the data before returning it
    serializer = PostSerializer(posts, many=True)
    return Response(serializer.data)