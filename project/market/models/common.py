
from django.db import models


class BaseModel(models.Model):
    created_at = models.DateTimeField(
        auto_now_add=True,
        verbose_name="تاریخ ایجاد",
    )
    updated_at = models.DateTimeField(
        auto_now=True,
        verbose_name="تاریخ آخرین ویرایش",
    )
    is_active = models.BooleanField(
        default=True,
        verbose_name="وضعیت فعال",
    )

    class Meta:
        abstract = True


class BaseImage(models.Model):
    image = models.ImageField(
        upload_to="market/",
        verbose_name="تصویر",
    )
    created_at = models.DateTimeField(
        auto_now_add=True,
        verbose_name="تاریخ ایجاد",
    )

    class Meta:
        abstract = True


class BaseNote(models.Model):
    title = models.CharField(
        max_length=255,
        verbose_name="عنوان",
    )
    content = models.TextField(
        verbose_name="محتوا",
    )
    created_at = models.DateTimeField(
        auto_now_add=True,
        verbose_name="تاریخ ایجاد",
    )
    updated_at = models.DateTimeField(
        auto_now=True,
        verbose_name="تاریخ آخرین ویرایش",
    )

    class Meta:
        abstract = True
