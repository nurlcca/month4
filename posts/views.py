from django.http import HttpRequest, HttpResponse
from django.shortcuts import redirect, render, get_object_or_404

from posts.models import Post


# Create your views here.
def hello(request):
    return HttpResponse("Hello Django!")


def main(request):

    return render(request, "base.html")


def about(request):

    return HttpResponse("<h1>About us</h1> <a href='/'>Main</a>")


def get_posts(request):
    post = Post.objects.all()

    return render(request, "posts/posts_view.html", context={"posts": post})

def get_post(request, id):
    post = get_object_or_404(Post, pk=id)
    return render(request, "posts/post_detail.html", context={"post": post})

def create_post(request: HttpRequest):
    if request.method == "GET" :
        return render(request, "posts/create_post.html")
    
    if request.method == "POST":
        header = request.POST.get("header")
        description = request.POST.get("description")
    
    Post.objects.create(header=header, description=description)
    return redirect("posts_list")