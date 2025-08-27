from django.core.paginator import Paginator
from django.shortcuts import render, get_object_or_404
from blog.models import Post, Page


PER_PAGE = 9

def index(request):
    posts = Post.objects.get_published()
    paginator = Paginator(posts, PER_PAGE)
    page_number = request.GET.get("page")
    page_obj = paginator.get_page(page_number)

    return render(
        request,
        'blog/pages/index.html',
        {
            'page_obj': page_obj,
        }
    )


def page(request, slug):
    page_obj = get_object_or_404(
        Page.objects.filter(is_published=True),
        slug=slug
    )

    return render(
        request,
        'blog/pages/page.html',
        {
            'page': page_obj,
        }
    )


def post(request, slug):
    post_obj = get_object_or_404(
        Post.objects.filter(is_published=True),
        slug=slug
    )

    return render(
        request,
        'blog/pages/post.html',
        {
            'post': post_obj,
        }
    )