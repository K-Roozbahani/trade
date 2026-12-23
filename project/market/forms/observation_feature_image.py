from django import forms

from market.models import ObservationFeatureImage


class ObservationFeatureImageCreateForm(forms.ModelForm):
    class Meta:
        model = ObservationFeatureImage
        fields = [
            "image",
        ]