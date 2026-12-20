
from django.core.exceptions import ValidationError
from django.db import models

from market.constants import Direction
from .common import BaseImage, BaseModel, BaseNote


class MarketReview(BaseModel):
    observation = models.ForeignKey(
        "market.Observation",
        on_delete=models.CASCADE,
        related_name="reviews",
        verbose_name="Observation",
    )
    observation_timeframe = models.ForeignKey(
        "market.ObservationTimeframe",
        on_delete=models.SET_NULL,
        related_name="market_reviews",
        null=True,
        blank=True,
        verbose_name="Observation Timeframe",
    )
    reviewed_at = models.DateTimeField(
        verbose_name="Reviewed At",
    )
    start_price = models.DecimalField(
        max_digits=20,
        decimal_places=8,
        verbose_name="Start Price",
    )
    end_price = models.DecimalField(
        max_digits=20,
        decimal_places=8,
        verbose_name="End Price",
    )
    highest_price = models.DecimalField(
        max_digits=20,
        decimal_places=8,
        verbose_name="Highest Price",
    )
    lowest_price = models.DecimalField(
        max_digits=20,
        decimal_places=8,
        verbose_name="Lowest Price",
    )
    actual_direction = models.CharField(
        max_length=20,
        choices=Direction.choices,
        verbose_name="Actual Direction",
    )

    class Meta:
        verbose_name = "Market Review"
        verbose_name_plural = "Market Reviews"
        ordering = ["-reviewed_at"]

    def __str__(self):
        return f"{self.observation} - {self.reviewed_at}"

    def clean(self):
        super().clean()

        if (
            self.observation_id
            and self.observation_timeframe_id
            and self.observation_timeframe.observation_id != self.observation_id
        ):
            raise ValidationError({
                "observation_timeframe": (
                    "The selected timeframe does not belong to this observation."
                )
            })


class MarketReviewImage(BaseImage):
    market_review = models.ForeignKey(
        MarketReview,
        on_delete=models.CASCADE,
        related_name="images",
        verbose_name="Market Review",
    )

    class Meta:
        verbose_name = "Market Review Image"
        verbose_name_plural = "Market Review Images"

    def __str__(self):
        return f"Image - {self.market_review}"


class MarketReviewNote(BaseNote):
    market_review = models.ForeignKey(
        MarketReview,
        on_delete=models.CASCADE,
        related_name="notes",
        verbose_name="Market Review",
    )

    class Meta:
        verbose_name = "Market Review Note"
        verbose_name_plural = "Market Review Notes"

    def __str__(self):
        return self.title
