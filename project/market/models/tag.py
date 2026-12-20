from django.db import models

from .common import BaseSlugModel


class Tag(BaseSlugModel):
    name = models.CharField(
        max_length=100,
        verbose_name="Name",
    )
    slug = models.SlugField(
        max_length=100,
        verbose_name="Slug",
    )
    description = models.TextField(
        blank=True,
        verbose_name="Description",
    )
    color = models.CharField(
        max_length=20,
        blank=True,
        verbose_name="Color",
    )

    class Meta:
        verbose_name = "Tag"
        verbose_name_plural = "Tags"
        ordering = ["name"]

    def __str__(self):
        return self.name