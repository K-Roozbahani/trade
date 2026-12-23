from django import forms

from market.models import ObservationImage


class ObservationImageCreateForm(forms.ModelForm):
    class Meta:
        model = ObservationImage
        fields = [
            "image",
        ]