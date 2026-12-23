from django import forms

from market.models import ObservationFeatureNote


class ObservationFeatureNoteCreateForm(forms.ModelForm):
    class Meta:
        model = ObservationFeatureNote
        fields = [
            "title",
            "content",
        ]

        widgets = {
            "content": forms.Textarea(
                attrs={"rows": 5},
            ),
        }