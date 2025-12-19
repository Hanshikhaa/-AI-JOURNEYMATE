from django import forms

# Choices for Places Dropdown
PLACES_CHOICES = [
    ("Ooty", "Ooty"),
    ("Rammakalmedu", "Rammakalmedu"),
    ("Goa", "Goa"),
    ("Varkala", "Varkala"),
    ("Jaipur", "Jaipur"),
    ("Coorg", "Coorg"),
    ("Manali", "Manali"),
    ("Munnar", "Munnar"),
]

class RegistrationForm(forms.Form):
    name = forms.CharField(max_length=100, label="Full Name", widget=forms.TextInput(attrs={'class': 'form-control'}))
    email = forms.EmailField(label="Email", widget=forms.EmailInput(attrs={'class': 'form-control'}))
    place = forms.ChoiceField(choices=PLACES_CHOICES, label="Select Place", widget=forms.Select(attrs={'class': 'form-control'}))
