from django.shortcuts import render
from .models import MenuItem, Category


def menu_list(request):
    items = MenuItem.objects.filter(is_available=True).select_related("category")
    categories = Category.objects.all()
    return render(request, "menu/menu_list.html", {"items": items, "categories": categories})
