from django.shortcuts import render

from Blog_app.models import Post

# Create your views here.

def Post_list(request):
    post = Post.objects.all().order_by('-created_at')
    return render(request, 'post_list.html', {'posts': post})