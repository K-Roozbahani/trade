from django import forms

from market.models import ObservationTimeframeImage


class ObservationTimeframeImageCreateForm(forms.ModelForm):
    class Meta:
        model = ObservationTimeframeImage
        fields = [
            "image",
        ]