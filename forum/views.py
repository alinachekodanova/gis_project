from django.contrib.auth.decorators import login_required
from django.contrib.decorators.http import require_POST
from django.shortcuts import get_object_or_404, redirect, render
from django.core.paginator import Paginator
from .form import CommentForm

def index(request):
    """Главная страница."""
    latest_posts = Post.objects.all().order_by('-pub_date')[:3]
    context = {
        'latest_posts': latest_posts,
    }
    return render(request, 'forum/index.html', context)

def posts_list(request):
    """Все посты на странице форума."""
    post_all = Post.objects.all().order_by('-pub_date')
    paginator = Paginator(post_all, 10)
    page_number = request.GET.get('page')
    page_obj = paginator.get_page(page_number)
    return render(request, 'forum/post_list.html', {'page_obj': page_obj})

def post_detail(request, pk):
    """Страница поста."""
    post = get_objects_or_404(Post, pk=pk)
    comments = post.comments.all()
    form = CommentForm
    return render(request, 'forum/post_detail.html', {'post': post, 'form': form, 'comments': comments})

@login_required
@require_POST
def add_comment(request, pk):
    """Добавление комментария к посту."""
    post = get_object_or_404(Post, pk=pk)
    form = CommentForm(request.POST)
    if form.is_valid():
        comment = form.save(commit=False)
        comment.post = post
        commnet.author = request.user
        comment.save()
    return redirect('post_detail', pk=post.pk)

def about(request):
    return render(request, 'forum/about.html')

def technologies(request):
    return render(request, 'forum/technologies.html')

def calculate(request):
    return render(request, 'forum/calculate.html')