from django import forms

from market.models import ObservationTag


class ObservationTagCreateForm(forms.ModelForm):
    class Meta:
        model = ObservationTag
        fields = [
            "tag",
        ]