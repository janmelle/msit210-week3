from django.shortcuts import render, redirect
from django.http import HttpResponseBadRequest
from pages.models import Post

# Create your views here.
def home(request):
    context = {
        'title': 'home',
        'features': ['Django', 'Templates', 'Static', 'Models', 'ORM', 'CRUD'],
    }
    return render(request, 'home.html', context)

def about(request):
    return render(request, 'about.html', {'title': 'about'})

def hello(request, name):
    return render(request, 'hello.html', {'name': name, 'title': 'hello'})

def gallery(request):
    images = ['img1.jpg', 'img2.jpg', 'img3.jpg']
    return render(request, 'gallery.html', {'title': 'gallery', 'images': images})

def page_not_found_view(request, exception):
    return render(request, '404.html', status=404)

def server_error_view(request):
    return render(request, '500.html', status=500)

def post_list(request):
    posts = Post.objects.all()
    return render(request, 'post_list.html', {'posts':posts})

def post_detail(request, pk):
    post = Post.objects.get(id=pk)
    return render(request, 'post_view.html', {'post':post})

def post_new(request):
    if request.method == 'POST':
        title = request.POST.get('title')
        body = request.POST.get('body')
        if not title or not body:
            return HttpResponseBadRequest('Title and body are reuired.')
        Post.objects.create(
            title=title,
            body=body
        )
        return redirect('post_list')
    return render(request, 'post_form.html')

def post_update(request, pk):
    post = Post.objects.get(id=pk)
    if request.method == 'POST':
        post.title = request.POST.get('title') or post.title
        post.body = request.POST.get('body') or post.body
        post.save()
        return redirect('post_list')
    return render(request, 'post_form.html', {'post': post})

def post_delete(request, pk):
    post = Post.objects.get(id=pk)
    post.delete()
    return redirect('post_list')