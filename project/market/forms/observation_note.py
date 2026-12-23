from django import forms

from market.models import ObservationNote


class ObservationNoteCreateForm(forms.ModelForm):
    class Meta:
        model = ObservationNote
        fields = [
            "title",
            "content",
        ]

        widgets = {
            "content": forms.Textarea(
                attrs={"rows": 5},
            ),
        }