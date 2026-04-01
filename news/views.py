from django.shortcuts import render
from .models import Category, News


def home(request):
    categories = Category.objects.all()
    news = News.objects.all()

    context = {
        'categories': categories,
        'news': news
    }

    return render(request,'index.html',context)


def detail_new(request,id):
    news = News.objects.get(id=id)


    context = {
        'news': news
    }

    return render(request,'detail.html',context)