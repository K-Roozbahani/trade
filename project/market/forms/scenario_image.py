from django import forms

from market.models import ScenarioImage


class ScenarioImageCreateForm(forms.ModelForm):
    class Meta:
        model = ScenarioImage
        fields = [
            "image",
        ]