
from django.db import models

from market.constants import Direction
from .common import BaseImage, BaseModel, BaseNote


class Scenario(BaseModel):
    observation = models.ForeignKey(
        "market.Observation",
        on_delete=models.CASCADE,
        related_name="scenarios",
        verbose_name="Observation",
    )
    direction = models.CharField(
        max_length=20,
        choices=Direction.choices,
        verbose_name="Direction",
    )
    price = models.DecimalField(
        max_digits=20,
        decimal_places=8,
        verbose_name="Entry Price",
    )
    stop_loss = models.DecimalField(
        max_digits=20,
        decimal_places=8,
        verbose_name="Stop Loss",
    )
    take_profit = models.DecimalField(
        max_digits=20,
        decimal_places=8,
        verbose_name="Take Profit",
    )
    risk_reward = models.DecimalField(
        max_digits=10,
        decimal_places=2,
        verbose_name="Risk/Reward Ratio",
    )
    result = models.BooleanField(
        null=True,
        blank=True,
        verbose_name="Result",
    )
    real = models.BooleanField(
        default=False,
        verbose_name="Real Trade",
    )
    start_time = models.DateTimeField(
        verbose_name="Start Time",
    )

    class Meta:
        verbose_name = "Scenario"
        verbose_name_plural = "Scenarios"
        ordering = ["-start_time"]

    def __str__(self):
        return f"{self.observation} - {self.get_direction_display()}"


class ScenarioImage(BaseImage):
    scenario = models.ForeignKey(
        Scenario,
        on_delete=models.CASCADE,
        related_name="images",
        verbose_name="Scenario",
    )

    class Meta:
        verbose_name = "Scenario Image"
        verbose_name_plural = "Scenario Images"

    def __str__(self):
        return f"Image - {self.scenario}"


class ScenarioNote(BaseNote):
    scenario = models.ForeignKey(
        Scenario,
        on_delete=models.CASCADE,
        related_name="notes",
        verbose_name="Scenario",
    )

    class Meta:
        verbose_name = "Scenario Note"
        verbose_name_plural = "Scenario Notes"

    def __str__(self):
        return self.title