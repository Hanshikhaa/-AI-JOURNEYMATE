from django.shortcuts import render, redirect
from django.contrib import messages
from .forms import RegistrationForm

# Sample places data with unique IDs
PLACES = [
    {"id": 1, "name": "Ooty", "description": "Beautiful hill station", "best_time_to_visit": "April-June", "interest": "Nature", "image": "images/ooty.jpg"},
    {"id": 2, "name": "Goa", "description": "Beaches and nightlife", "best_time_to_visit": "Nov-Feb", "interest": "Beach", "image": "images/goa.jpg"},
    {"id": 3, "name": "Jaipur", "description": "Historic forts and palaces", "best_time_to_visit": "Oct-Mar", "interest": "History", "image": "images/jaipur.jpg"},
    {"id": 4, "name": "Manali", "description": "Adventure sports and snow", "best_time_to_visit": "Dec-Feb", "interest": "Adventure", "image": "images/manali.jpg"},
    {"id": 5, "name": "Coorg", "description": "Coffee plantations and hills", "best_time_to_visit": "Oct-Mar", "interest": "Nature", "image": "images/coorg.jpg"},
    {"id": 6, "name": "Munnar", "description": "Tea gardens and hills", "best_time_to_visit": "Sep-Mar", "interest": "Nature", "image": "images/munnar.jpg"},
    {"id": 7, "name": "Varkala", "description": "Cliffs and beaches", "best_time_to_visit": "Nov-Mar", "interest": "Beach", "image": "images/varkala.jpg"},
    {"id": 8, "name": "Rammakalmedu", "description": "Windy hills and trekking", "best_time_to_visit": "Sep-Feb", "interest": "Adventure", "image": "images/rammakalmedu.jpg"},
    {"id": 9, "name": "Wonderla", "description": "Exciting amusement park with rides and water slides", "best_time_to_visit": "All year", "interest": "Adventure", "image": "images/wonderla.jpg"},
]

# Homepage view
def homepage(request):
    return render(request, 'blog/homepage.html')

# Places list view
def places_list(request):
    context = {"places": PLACES}
    return render(request, 'blog/places.html', context)

# Place detail view
def place_detail(request, place_id):
    place = next((p for p in PLACES if p["id"] == place_id), None)
    if not place:
        messages.error(request, "Place not found")
        return redirect('places_list')
    return render(request, 'blog/place_detail.html', {"place": place})

# Registration view
def register(request):
    if request.method == "POST":
        form = RegistrationForm(request.POST)
        if form.is_valid():
            # Normally, save form data to DB if using a model
            messages.success(request, "Registration Successful!")  # Add success message
            return redirect('register')  # Redirect after POST to prevent resubmission
    else:
        form = RegistrationForm()
    return render(request, 'blog/register.html', {'form': form})

# AI recommendation view
def ai_recommend(request):
    recommendations = []
    selected_interest = ''

    if request.method == 'POST':
        selected_interest = request.POST.get('interest', '')
        recommendations = [place for place in PLACES if place['interest'] == selected_interest]

    context = {
        'recommendations': recommendations,
        'selected_interest': selected_interest
    }
    return render(request, 'blog/ai_recommend.html', context)