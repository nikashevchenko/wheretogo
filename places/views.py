from django.shortcuts import render, get_object_or_404, redirect
from places.forms import PlaceForm
from places.models import Place
import random

def get_random_place(request):
   selected_place = None


   if request.method == 'POST':
       places = list(Place.objects.all())
       if places:
           weighted_list = []
           for place in places:

               if place.rating > 0:
                   weighted_list.extend([place] * int(place.rating))
           if weighted_list:

               selected_place = random.choice(weighted_list)
           else:
               selected_place = random.choice(places)
       else:
         selected_place = None
   context = {'selected_place': selected_place}
   return render(request, 'main_page.html', context)

def places_list(request):
    all_places = Place.objects.all().order_by('-created_at')
    context = {'places': all_places}
    return render(request, 'places_list.html', context)


def place_detail(request, place_id):
    place = get_object_or_404(Place, pk=place_id)
    context = {'place': place}
    return render(request, 'place_detail.html', context)


def add_place(request):
    if request.method == 'POST':
        form = PlaceForm(request.POST, request.FILES)
        if form.is_valid():
            form.save()
            return redirect('places_list')
    else:
        form = PlaceForm()

    context = {'form': form}
    return render(request, 'add_place.html', context)


