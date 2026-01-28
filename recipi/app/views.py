from pickle import GET
from django.shortcuts import render, redirect, get_object_or_404
from .models import Recipe

def recipes(request):
    if request.method == 'POST':
        Recipe.objects.create(
            recipe_name=request.POST.get('recipe_name'),
            recipe_description=request.POST.get('recipe_description'),
            recipe_image=request.FILES.get('recipe_image'),
        )
        return redirect('/')

    queryset = Recipe.objects.filter(is_active=True)

    if request.GET.get('search'):
        queryset = queryset.filter(
            recipe_name__icontains=request.GET.get('search')
        )

    return render(request, 'recipes.html', {'recipes': queryset})


def delete_recipe(request, id):
    recipe = Recipe.objects.get( id=id)
    recipe.is_active = False   # soft delete ke liye ye h
    recipe.save()
    return redirect('/')


def update_recipe(request, id):
    recipe = Recipe.objects.get( id=id)
    if request.method == 'POST':
        recipe.recipe_name = request.POST.get('recipe_name')
        recipe.recipe_description = request.POST.get('recipe_description')
        if request.FILES.get('recipe_image'):
            recipe.recipe_image = request.FILES.get('recipe_image')
        recipe.save()
        return redirect('/')

    return render(request, 'update_recipe.html', {'recipe': recipe})
