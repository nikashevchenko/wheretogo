
from django import forms
from .models import Place

class PlaceForm(forms.ModelForm):
    class Meta:
        model = Place
        fields = ['name', 'short_description', 'description', 'place_type', 'location', 'rating']
        widgets = {
            'description': forms.Textarea(attrs={'rows': 4}),
        }

    def clean_rating(self):
        rating = self.cleaned_data.get('rating')
        if not 1 <= rating <= 5:
            raise forms.ValidationError("Рейтинг має бути цілим числом від 1 до 5.")
        return rating