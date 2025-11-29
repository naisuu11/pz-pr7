from django.shortcuts import render
from .models import Film

def film_list(request):
    films = Film.objects.all()

    search_query = request.GET.get('search', '').strip()
    if search_query:
        films = films.filter(title__icontains=search_query)

    context = {
        'films': films,
        'search_query': search_query,
    }
    return render(request, 'film_list.html', context)


def advanced_search(request):
    films = Film.objects.all()


    genre_filter = request.GET.get('genre', '').strip()
    year_min = request.GET.get('year_min', '').strip()
    year_max = request.GET.get('year_max', '').strip()
    rating_min = request.GET.get('rating_min', '').strip()
    rating_max = request.GET.get('rating_max', '').strip()

    # Фильтрация по жанру
    if genre_filter:
        films = films.filter(genre__icontains=genre_filter)

    # Фильтрация по году выхода
    if year_min.isdigit():
        films = films.filter(release_year__gte=int(year_min))
    if year_max.isdigit():
        films = films.filter(release_year__lte=int(year_max))

    # Фильтрация по рейтингу
    if rating_min.replace('.', '', 1).isdigit():  # Проверка на число (включая десятичные)
        films = films.filter(rating__gte=float(rating_min))
    if rating_max.replace('.', '', 1).isdigit():
        films = films.filter(rating__lte=float(rating_max))

    context = {
        'films': films,
        'genre_filter': genre_filter,
        'year_min': year_min,
        'year_max': year_max,
        'rating_min': rating_min,
        'rating_max': rating_max,
    }

    return render(request, 'advanced_search.html', context)