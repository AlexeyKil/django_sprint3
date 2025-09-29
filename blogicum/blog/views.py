from django.utils import timezone
from django.shortcuts import render, get_object_or_404
from .models import Post, Category


def index(request):
    """
    Главная страница блога.

    Отображает последние 5 опубликованных постов,
    которые соответствуют следующим условиям:
    - Пост опубликован (is_published=True).
    - Дата публикации меньше или равна текущей дате
        (pub_date__lte=timezone.now()).
    - Категория поста опубликована (category__is_published=True).

    Args:
        request (HttpRequest): Объект запроса.

    Returns:
        HttpResponse: Ответ с отрендеренным шаблоном 'blog/index.html'.
    """
    posts = Post.objects.filter(
        is_published=True,
        pub_date__lte=timezone.now(),
        category__is_published=True
    )[:5]
    return render(request, 'blog/index.html', {'post_list': posts})


def post_detail(request, post_id):
    """
    Страница деталей поста.

    Отображает детали конкретного поста,
    если он соответствует следующим условиям:
    - Пост опубликован (is_published=True).
    - Дата публикации меньше или равна текущей дате
        (pub_date__lte=timezone.now()).
    - Категория поста опубликована (category__is_published=True).

    Args:
        request (HttpRequest): Объект запроса.
        post_id (int): Идентификатор поста.

    Returns:
        HttpResponse: Ответ с отрендеренным шаблоном 'blog/detail.html'.
    """
    post = get_object_or_404(
        Post,
        pk=post_id,
        is_published=True,
        pub_date__lte=timezone.now(),
        category__is_published=True
    )
    return render(request, 'blog/detail.html', {'post': post})


def category_posts(request, category_slug):
    """
    Страница постов в категории.

    Отображает все опубликованные посты в
    указанной категории,
    если категория опубликована.
    Посты должны соответствовать следующим условиям:
    - Пост опубликован (is_published=True).
    - Дата публикации меньше или равна текущей дате
        (pub_date__lte=timezone.now()).
    - Категория поста опубликована (category__is_published=True).

    Args:
        request (HttpRequest): Объект запроса.
        category_slug (str):
            Уникальный идентификатор категории (slug).

    Returns:
        HttpResponse:
            Ответ с отрендеренным шаблоном 'blog/category.html'.
    """
    category = get_object_or_404(
        Category,
        slug=category_slug,
        is_published=True
    )
    posts = category.posts.select_related('category').filter(
        pub_date__lte=timezone.now(),
        is_published=True,
        category__is_published=True
    )
    context = {
        'category': category,
        'post_list': posts
    }
    return render(request, 'blog/category.html', context)
