from .forms import RecipeForm
from django.shortcuts import render, redirect
from django.contrib.auth.decorators import login_required
from .models import Recipe, Like
from django.contrib.auth.forms import UserCreationForm
from django.contrib.auth import login
from django.shortcuts import render, redirect
from django.contrib.auth.models import User
from django.shortcuts import get_object_or_404
from django.shortcuts import get_object_or_404, redirect
from .models import Recipe, Rating
from django.contrib.auth.decorators import login_required

@login_required
def profile(request):
    return render(request, 'profile.html')

@login_required
def home(request):
    recipes = Recipe.objects.all().order_by('-created_at')

    query = request.GET.get('q')
    if query:
        recipes = recipes.filter(title__icontains=query)
    else:
        recipes = Recipe.objects.all()


    return render(request, 'home.html', {'recipes': recipes})



@login_required
def add_recipe(request):
    if request.method == "POST":
        form = RecipeForm(request.POST, request.FILES)
        if form.is_valid():
            recipe = form.save(commit=False)
            recipe.user = request.user
            recipe.save()
            return redirect('home')
    else:
        form = RecipeForm()

    return render(request, 'add_recipe.html', {'form': form})



def register(request):
    if request.method == "POST":
        form = UserCreationForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('login')
    else:
        form = UserCreationForm()

    return render(request, 'register.html', {'form': form})

@login_required
def edit_recipe(request, id):
    recipe = Recipe.objects.get(id=id, user=request.user)

    if request.method == "POST":
        recipe.title = request.POST['title']
        recipe.category = request.POST['category']
        recipe.ingredients = request.POST['ingredients']
        recipe.steps = request.POST['steps']

        if request.FILES.get('image'):
            recipe.image = request.FILES.get('image')

        recipe.save()
        return redirect('home')

    return render(request, 'edit_recipe.html', {'recipe': recipe})


@login_required
def delete_recipe(request, id):
    recipe = Recipe.objects.get(id=id, user=request.user)
    recipe.delete()
    return redirect('home')

@login_required
def toggle_like(request, recipe_id):
    recipe = get_object_or_404(Recipe, id=recipe_id)

    like, created = Like.objects.get_or_create(
        user=request.user,
        recipe=recipe
    )

    if not created:
        like.delete()

    return redirect('home')

@login_required
def add_comment(request, id):
    recipe = get_object_or_404(Recipe, id=id)

    if request.method == "POST":
        text = request.POST.get('text')
        if text:
            Comment.objects.create(
                user=request.user,
                recipe=recipe,
                text=text
            )

    return redirect('home')

def rate_recipe(request, recipe_id):
    recipe = get_object_or_404(Recipe, id=recipe_id)

    if request.method == "POST":
        value = request.POST.get("value")

        Rating.objects.update_or_create(
            user=request.user,
            recipe=recipe,
            defaults={"value": value}
        )

    return redirect('home')