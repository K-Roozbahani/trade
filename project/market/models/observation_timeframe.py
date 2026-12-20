
from django.db import models

from market.constants import Direction
from .common import BaseImage, BaseModel, BaseNote


class ObservationTimeframe(BaseModel):
    observation = models.ForeignKey(
        "market.Observation",
        on_delete=models.CASCADE,
        related_name="timeframes",
        verbose_name="مشاهده بازار",
    )
    timeframe = models.CharField(
        max_length=20,
        verbose_name="تایم‌فریم",
    )
    direction = models.CharField(
        max_length=20,
        choices=Direction.choices,
        verbose_name="جهت بازار",
    )

    class Meta:
        verbose_name = "تایم‌فریم مشاهده"
        verbose_name_plural = "تایم‌فریم‌های مشاهده"
        ordering = ["timeframe"]
        constraints = [
            models.UniqueConstraint(
                fields=["observation", "timeframe"],
                name="unique_observation_timeframe",
            ),
        ]

    def __str__(self):
        return f"{self.observation} - {self.timeframe}"


class ObservationTimeframeImage(BaseImage):
    observation_timeframe = models.ForeignKey(
        ObservationTimeframe,
        on_delete=models.CASCADE,
        related_name="images",
        verbose_name="تایم‌فریم مشاهده",
    )

    class Meta:
        verbose_name = "تصویر تایم‌فریم"
        verbose_name_plural = "تصاویر تایم‌فریم"

    def __str__(self):
        return f"تصویر {self.observation_timeframe}"


class ObservationTimeframeNote(BaseNote):
    observation_timeframe = models.ForeignKey(
        ObservationTimeframe,
        on_delete=models.CASCADE,
        related_name="notes",
        verbose_name="تایم‌فریم مشاهده",
    )

    class Meta:
        verbose_name = "یادداشت تایم‌فریم"
        verbose_name_plural = "یادداشت‌های تایم‌فریم"

    def __str__(self):
        return self.title
