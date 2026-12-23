from django import forms

from market.models import ScenarioNote


class ScenarioNoteCreateForm(forms.ModelForm):
    class Meta:
        model = ScenarioNote
        fields = [
            "title",
            "content",
        ]

        widgets = {
            "content": forms.Textarea(
                attrs={"rows": 5},
            ),
        }