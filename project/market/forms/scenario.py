from django import forms

from market.models import Scenario


class ScenarioCreateForm(forms.ModelForm):
    class Meta:
        model = Scenario
        fields = [
            "direction",
            "price",
            "stop_loss",
            "take_profit",
            "risk_reward",
            "result",
            "real",
            "start_time",
        ]

        widgets = {
            "start_time": forms.DateTimeInput(
                attrs={"type": "datetime-local"},
                format="%Y-%m-%dT%H:%M",
            ),
        }