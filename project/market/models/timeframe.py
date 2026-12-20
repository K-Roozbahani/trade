
from django.db import models

from .common import BaseModel


class Timeframe(BaseModel):
    name = models.CharField(
        max_length=50,
        unique=True,
        verbose_name="Name",
    )
    code = models.CharField(
        max_length=20,
        unique=True,
        verbose_name="Code",
    )

    class Meta:
        verbose_name = "Timeframe"
        verbose_name_plural = "Timeframes"
        ordering = ["name"]

    def __str__(self):
        return self.code
