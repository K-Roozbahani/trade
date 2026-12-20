from django.core.exceptions import ValidationError
from django.db import models

from market.constants import FeatureValueType
from .common import BaseImage, BaseModel, BaseNote


class FeatureCategory(BaseModel):
    name = models.CharField(
        max_length=100,
        verbose_name="نام دسته",
    )
    slug = models.SlugField(
        max_length=120,
        verbose_name="شناسه متنی",
    )
    description = models.TextField(
        blank=True,
        verbose_name="توضیحات",
    )
    ordering = models.PositiveSmallIntegerField(
        default=0,
        verbose_name="ترتیب نمایش",
    )

    class Meta:
        verbose_name = "دسته ویژگی"
        verbose_name_plural = "دسته‌های ویژگی"
        ordering = ["ordering", "name"]

    def __str__(self):
        return self.name


class FeatureDefinition(BaseModel):
    category = models.ForeignKey(
        FeatureCategory,
        on_delete=models.PROTECT,
        related_name="definitions",
        verbose_name="دسته‌بندی",
    )
    name = models.CharField(
        max_length=255,
        verbose_name="نام ویژگی",
    )
    slug = models.SlugField(
        max_length=255,
        verbose_name="شناسه متنی",
    )
    value_type = models.CharField(
        max_length=20,
        choices=FeatureValueType.choices,
        verbose_name="نوع مقدار",
    )
    options = models.JSONField(
        default=list,
        blank=True,
        verbose_name="گزینه‌ها",
    )
    tags = models.ManyToManyField(
        "market.Tag",
        through="market.FeatureDefinitionTag",
        related_name="feature_definitions",
        verbose_name="برچسب‌ها",
    )
    is_filterable = models.BooleanField(
        default=True,
        verbose_name="قابل استفاده در جست‌وجو",
    )

    class Meta:
        verbose_name = "تعریف ویژگی"
        verbose_name_plural = "تعریف ویژگی‌ها"
        ordering = ["category__ordering", "name"]

    def __str__(self):
        return self.name


class FeatureDefinitionNote(BaseNote):
    feature_definition = models.ForeignKey(
        FeatureDefinition,
        on_delete=models.CASCADE,
        related_name="notes",
        verbose_name="تعریف ویژگی",
    )

    class Meta:
        verbose_name = "یادداشت تعریف ویژگی"
        verbose_name_plural = "یادداشت‌های تعریف ویژگی"

    def __str__(self):
        return self.title


class FeatureDefinitionTag(models.Model):
    feature_definition = models.ForeignKey(
        FeatureDefinition,
        on_delete=models.CASCADE,
        related_name="feature_definition_tags",
        verbose_name="تعریف ویژگی",
    )
    tag = models.ForeignKey(
        "market.Tag",
        on_delete=models.PROTECT,
        related_name="feature_definition_tags",
        verbose_name="برچسب",
    )

    class Meta:
        verbose_name = "برچسب تعریف ویژگی"
        verbose_name_plural = "برچسب‌های تعریف ویژگی"

    def __str__(self):
        return f"{self.feature_definition} - {self.tag}"


class ObservationFeature(BaseModel):
    observation_timeframe = models.ForeignKey(
        "market.ObservationTimeframe",
        on_delete=models.CASCADE,
        related_name="features",
        verbose_name="تایم‌فریم مشاهده",
    )
    feature = models.ForeignKey(
        FeatureDefinition,
        on_delete=models.PROTECT,
        related_name="observations",
        verbose_name="ویژگی",
    )
    value_number = models.DecimalField(
        max_digits=20,
        decimal_places=8,
        null=True,
        blank=True,
        verbose_name="مقدار عددی",
    )
    value_boolean = models.BooleanField(
        null=True,
        blank=True,
        verbose_name="مقدار صحیح یا غلط",
    )
    value_choice = models.CharField(
        max_length=255,
        blank=True,
        verbose_name="مقدار انتخابی",
    )
    value_text = models.TextField(
        blank=True,
        verbose_name="مقدار متنی",
    )

    class Meta:
        verbose_name = "ویژگی مشاهده"
        verbose_name_plural = "ویژگی‌های مشاهده"
        constraints = [
            models.UniqueConstraint(
                fields=["observation_timeframe", "feature"],
                name="unique_observation_timeframe_feature",
            ),
        ]

    def __str__(self):
        return f"{self.feature} - {self.observation_timeframe}"

    def clean(self):
        super().clean()

        if not self.feature_id:
            return

        values = {
            FeatureValueType.NUMBER: self.value_number is not None,
            FeatureValueType.BOOLEAN: self.value_boolean is not None,
            FeatureValueType.CHOICE: bool(self.value_choice),
            FeatureValueType.TEXT: bool(self.value_text),
        }

        selected_type = self.feature.value_type

        if selected_type not in values:
            raise ValidationError({
                "feature": "نوع مقدار ویژگی معتبر نیست."
            })

        for value_type, has_value in values.items():
            if value_type == selected_type:
                if not has_value:
                    raise ValidationError({
                        self._value_field(value_type):
                            "ثبت مقدار برای این نوع ویژگی الزامی است."
                    })
            elif has_value:
                raise ValidationError({
                    self._value_field(value_type):
                        "این فیلد با نوع مقدار ویژگی مطابقت ندارد."
                })

    @staticmethod
    def _value_field(value_type):
        return {
            FeatureValueType.NUMBER: "value_number",
            FeatureValueType.BOOLEAN: "value_boolean",
            FeatureValueType.CHOICE: "value_choice",
            FeatureValueType.TEXT: "value_text",
        }[value_type]


class ObservationFeatureImage(BaseImage):
    observation_feature = models.ForeignKey(
        ObservationFeature,
        on_delete=models.CASCADE,
        related_name="images",
        verbose_name="ویژگی مشاهده",
    )

    class Meta:
        verbose_name = "تصویر ویژگی مشاهده"
        verbose_name_plural = "تصاویر ویژگی مشاهده"

    def __str__(self):
        return f"تصویر {self.observation_feature}"


class ObservationFeatureNote(BaseNote):
    observation_feature = models.ForeignKey(
        ObservationFeature,
        on_delete=models.CASCADE,
        related_name="notes",
        verbose_name="ویژگی مشاهده",
    )

    class Meta:
        verbose_name = "یادداشت ویژگی مشاهده"
        verbose_name_plural = "یادداشت‌های ویژگی مشاهده"

    def __str__(self):
        return self.title