from django.db import models
from django.utils.text import slugify


class BaseModel(models.Model):
    created_at = models.DateTimeField(
        auto_now_add=True,
        verbose_name="Created At",
    )
    updated_at = models.DateTimeField(
        auto_now=True,
        verbose_name="Updated At",
    )
    is_active = models.BooleanField(
        default=True,
        verbose_name="Is Active",
    )

    class Meta:
        abstract = True


class BaseSlugModel(BaseModel):
    name = models.CharField(
        max_length=255,
        verbose_name="Name",
    )
    slug = models.SlugField(
        max_length=100,
        unique=True,
        blank=True,
        verbose_name="Slug",
    )

    class Meta:
        abstract = True

    def save(self, *args, **kwargs):
        if not self.slug:
            base_slug = slugify(self.name)
            slug = base_slug
            counter = 2

            while type(self).objects.filter(slug=slug).exists():
                suffix = f"-{counter}"
                slug = f"{base_slug[:100 - len(suffix)]}{suffix}"
                counter += 1

            self.slug = slug

            update_fields = kwargs.get("update_fields")
            if update_fields is not None:
                kwargs["update_fields"] = set(update_fields) | {"slug"}

        super().save(*args, **kwargs)


class BaseImage(models.Model):
    image = models.ImageField(
        upload_to="market/",
        verbose_name="Image",
    )
    created_at = models.DateTimeField(
        auto_now_add=True,
        verbose_name="Created At",
    )

    class Meta:
        abstract = True


class BaseNote(models.Model):
    title = models.CharField(
        max_length=255,
        verbose_name="Title",
    )
    content = models.TextField(
        verbose_name="Content",
    )
    created_at = models.DateTimeField(
        auto_now_add=True,
        verbose_name="Created At",
    )
    updated_at = models.DateTimeField(
        auto_now=True,
        verbose_name="Updated At",
    )

    class Meta:
        abstract = True