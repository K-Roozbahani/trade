from django import forms

from market.models import ObservationFeature


class ObservationFeatureCreateForm(forms.ModelForm):
    class Meta:
        model = ObservationFeature
        fields = [
            "feature",
            "value_number",
            "value_boolean",
            "value_choice",
            "value_text",
        ]