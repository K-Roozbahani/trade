
from django.db import models

from market.constants import Direction
from .common import BaseImage, BaseModel, BaseNote


class ObservationTimeframe(BaseModel):
    observation = models.ForeignKey(
        "market.Observation",
        on_delete=models.CASCADE,
        related_name="timeframes",
        verbose_name="Observation",
    )
    timeframe = models.ForeignKey(
        "market.Timeframe",
        on_delete=models.PROTECT,
        related_name="observations",
        verbose_name="Timeframe",
    )
    direction = models.CharField(
        max_length=20,
        choices=Direction.choices,
        verbose_name="Direction",
    )

    class Meta:
        verbose_name = "Observation Timeframe"
        verbose_name_plural = "Observation Timeframes"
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
        verbose_name="Observation Timeframe",
    )

    class Meta:
        verbose_name = "Observation Timeframe Image"
        verbose_name_plural = "Observation Timeframe Images"

    def __str__(self):
        return f"Image - {self.observation_timeframe}"


class ObservationTimeframeNote(BaseNote):
    observation_timeframe = models.ForeignKey(
        ObservationTimeframe,
        on_delete=models.CASCADE,
        related_name="notes",
        verbose_name="Observation Timeframe",
    )

    class Meta:
        verbose_name = "Observation Timeframe Note"
        verbose_name_plural = "Observation Timeframe Notes"

    def __str__(self):
        return self.title
