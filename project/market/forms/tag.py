from django import forms

from market.models import Tag


class TagCreateForm(forms.ModelForm):
    class Meta:
        model = Tag
        fields = [
            "name",
            "slug",
            "description",
            "color",
        ]

        widgets = {
            "description": forms.Textarea(
                attrs={"rows": 4},
            ),
        }