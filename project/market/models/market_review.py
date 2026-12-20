from django.core.exceptions import ValidationError
from django.db import models

from market.constants import Direction
from .common import BaseImage, BaseModel, BaseNote


class MarketReview(BaseModel):
    observation = models.ForeignKey(
        "market.Observation",
        on_delete=models.CASCADE,
        related_name="reviews",
        verbose_name="مشاهده بازار",
    )
    observation_timeframe = models.ForeignKey(
        "market.ObservationTimeframe",
        on_delete=models.SET_NULL,
        related_name="market_reviews",
        null=True,
        blank=True,
        verbose_name="تایم‌فریم مشاهده",
    )
    reviewed_at = models.DateTimeField(
        verbose_name="زمان بررسی",
    )
    start_price = models.DecimalField(
        max_digits=20,
        decimal_places=8,
        verbose_name="قیمت شروع",
    )
    end_price = models.DecimalField(
        max_digits=20,
        decimal_places=8,
        verbose_name="قیمت پایان",
    )
    highest_price = models.DecimalField(
        max_digits=20,
        decimal_places=8,
        verbose_name="بالاترین قیمت",
    )
    lowest_price = models.DecimalField(
        max_digits=20,
        decimal_places=8,
        verbose_name="پایین‌ترین قیمت",
    )
    actual_direction = models.CharField(
        max_length=20,
        choices=Direction.choices,
        verbose_name="جهت واقعی بازار",
    )

    class Meta:
        verbose_name = "بررسی واقعی بازار"
        verbose_name_plural = "بررسی‌های واقعی بازار"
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
                    "تایم‌فریم انتخاب‌شده متعلق به این مشاهده بازار نیست."
                )
            })


class MarketReviewImage(BaseImage):
    market_review = models.ForeignKey(
        MarketReview,
        on_delete=models.CASCADE,
        related_name="images",
        verbose_name="بررسی بازار",
    )

    class Meta:
        verbose_name = "تصویر بررسی بازار"
        verbose_name_plural = "تصاویر بررسی بازار"

    def __str__(self):
        return f"تصویر {self.market_review}"


class MarketReviewNote(BaseNote):
    market_review = models.ForeignKey(
        MarketReview,
        on_delete=models.CASCADE,
        related_name="notes",
        verbose_name="بررسی بازار",
    )

    class Meta:
        verbose_name = "یادداشت بررسی بازار"
        verbose_name_plural = "یادداشت‌های بررسی بازار"

    def __str__(self):
        return self.title