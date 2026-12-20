from django.db import models

from market.constants import Direction
from .common import BaseImage, BaseModel, BaseNote


class Scenario(BaseModel):
    observation = models.ForeignKey(
        "market.Observation",
        on_delete=models.CASCADE,
        related_name="scenarios",
        verbose_name="مشاهده بازار",
    )
    direction = models.CharField(
        max_length=20,
        choices=Direction.choices,
        verbose_name="جهت سناریو",
    )
    price = models.DecimalField(
        max_digits=20,
        decimal_places=8,
        verbose_name="قیمت موردنظر",
    )
    stop_loss = models.DecimalField(
        max_digits=20,
        decimal_places=8,
        verbose_name="حد ضرر",
    )
    take_profit = models.DecimalField(
        max_digits=20,
        decimal_places=8,
        verbose_name="حد سود",
    )
    risk_reward = models.DecimalField(
        max_digits=10,
        decimal_places=2,
        verbose_name="نسبت ریسک به ریوارد",
    )
    result = models.BooleanField(
        null=True,
        blank=True,
        verbose_name="نتیجه سناریو",
    )
    real = models.BooleanField(
        default=False,
        verbose_name="معامله واقعی",
    )
    start_time = models.DateTimeField(
        verbose_name="زمان شروع سناریو",
    )

    class Meta:
        verbose_name = "سناریو"
        verbose_name_plural = "سناریوها"
        ordering = ["-start_time"]

    def __str__(self):
        return f"{self.observation} - {self.get_direction_display()}"


class ScenarioImage(BaseImage):
    scenario = models.ForeignKey(
        Scenario,
        on_delete=models.CASCADE,
        related_name="images",
        verbose_name="سناریو",
    )

    class Meta:
        verbose_name = "تصویر سناریو"
        verbose_name_plural = "تصاویر سناریو"

    def __str__(self):
        return f"تصویر {self.scenario}"


class ScenarioNote(BaseNote):
    scenario = models.ForeignKey(
        Scenario,
        on_delete=models.CASCADE,
        related_name="notes",
        verbose_name="سناریو",
    )

    class Meta:
        verbose_name = "یادداشت سناریو"
        verbose_name_plural = "یادداشت‌های سناریو"

    def __str__(self):
        return self.title