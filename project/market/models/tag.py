from django.db import models

from .common import BaseModel


class Tag(BaseModel):
    name = models.CharField(
        max_length=100,
        verbose_name="نام برچسب",
    )
    slug = models.SlugField(
        max_length=100,
        verbose_name="شناسه متنی",
    )
    description = models.TextField(
        blank=True,
        verbose_name="توضیحات",
    )
    color = models.CharField(
        max_length=20,
        blank=True,
        verbose_name="رنگ برچسب",
    )

    class Meta:
        verbose_name = "برچسب"
        verbose_name_plural = "برچسب‌ها"
        ordering = ["name"]

    def __str__(self):
        return self.name