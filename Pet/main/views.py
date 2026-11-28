from django.shortcuts import render, get_object_or_404
from .models import Post, Comment

def post_list(request):
    posts = Post.objects.all()
    post = {'title': 'Главная страница'}
    return render(request, 'main/index.html', {'posts': posts, 'post': post})

def post_detail(request, pk):
    post = get_object_or_404(Post, pk=pk)
    comments = Comment.objects.filter(post_id=pk)
    return render(request, 'main/post_detail.html', {'post': post, 'comments': comments})




