from django.shortcuts import render 
from .models import Quote
from django.shortcuts import redirect
from django.shortcuts import render, redirect, get_object_or_404
from django.http import JsonResponse
from django.core.exceptions import PermissionDenied


def home(request):

    if request.method == 'POST':

        if not request.user.has_perm('wisdom.add_quote'):
            raise PermissionDenied

        content = request.POST.get('content')
        author = request.POST.get('author')
        category = request.POST.get('category')

        quote = Quote(
            content=content,
            author=author,
            category=category
        )

        quote.save()

        return redirect('home')


    quotes = Quote.objects.all()

    context = {
        'cytaty': quotes
    }

    return render(request, 'wisdom/home.html', context)


def delete_quote(request, quote_id):

    if not request.user.has_perm('wisdom.delete_quote'):
        raise PermissionDenied

    if request.method == 'POST':

        quote = get_object_or_404(Quote, id=quote_id)

        quote.delete()

    return redirect('home')


def edit_quote(request, quote_id):

    if not request.user.has_perm('wisdom.change_quote'):
        raise PermissionDenied

    quote = get_object_or_404(Quote, id=quote_id)

    if request.method == 'POST':

        quote.content = request.POST.get('content')
        quote.author = request.POST.get('author')
        quote.category = request.POST.get('category')

        quote.save()

        return redirect('home')

    context = {
        'cytat': quote
    }

    return render(request, 'wisdom/edit.html', context)


def quotes_api(request):

    quotes = Quote.objects.values(
        'id',
        'content',
        'author',
        'category'
    )

    return JsonResponse(list(quotes), safe=False)