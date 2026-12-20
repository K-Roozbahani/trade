
from django.core.exceptions import ValidationError
from django.db import models

from market.constants import FeatureValueType
from .common import BaseImage, BaseModel, BaseNote, BaseSlugModel


class FeatureCategory(BaseSlugModel):
    description = models.TextField(
        blank=True,
        verbose_name="Description",
    )
    ordering = models.PositiveSmallIntegerField(
        default=0,
        verbose_name="Ordering",
    )

    class Meta:
        verbose_name = "Feature Category"
        verbose_name_plural = "Feature Categories"
        ordering = ["ordering", "name"]

    def __str__(self):
        return self.name


class FeatureDefinition(BaseSlugModel):
    category = models.ForeignKey(
        FeatureCategory,
        on_delete=models.PROTECT,
        related_name="definitions",
        verbose_name="Category",
    )
    value_type = models.CharField(
        max_length=20,
        choices=FeatureValueType.choices,
        verbose_name="Value Type",
    )
    options = models.JSONField(
        default=list,
        blank=True,
        verbose_name="Options",
    )
    tags = models.ManyToManyField(
        "market.Tag",
        through="market.FeatureDefinitionTag",
        related_name="feature_definitions",
        verbose_name="Tags",
    )
    is_filterable = models.BooleanField(
        default=True,
        verbose_name="Is Filterable",
    )

    class Meta:
        verbose_name = "Feature Definition"
        verbose_name_plural = "Feature Definitions"
        ordering = ["category__ordering", "name"]

    def __str__(self):
        return self.name


class FeatureDefinitionNote(BaseNote):
    feature_definition = models.ForeignKey(
        FeatureDefinition,
        on_delete=models.CASCADE,
        related_name="notes",
        verbose_name="Feature Definition",
    )

    class Meta:
        verbose_name = "Feature Definition Note"
        verbose_name_plural = "Feature Definition Notes"

    def __str__(self):
        return self.title


class FeatureDefinitionTag(models.Model):
    feature_definition = models.ForeignKey(
        FeatureDefinition,
        on_delete=models.CASCADE,
        related_name="feature_definition_tags",
        verbose_name="Feature Definition",
    )
    tag = models.ForeignKey(
        "market.Tag",
        on_delete=models.PROTECT,
        related_name="feature_definition_tags",
        verbose_name="Tag",
    )

    class Meta:
        verbose_name = "Feature Definition Tag"
        verbose_name_plural = "Feature Definition Tags"

    def __str__(self):
        return f"{self.feature_definition} - {self.tag}"


class ObservationFeature(BaseModel):
    observation_timeframe = models.ForeignKey(
        "market.ObservationTimeframe",
        on_delete=models.CASCADE,
        related_name="features",
        verbose_name="Observation Timeframe",
    )
    feature = models.ForeignKey(
        FeatureDefinition,
        on_delete=models.PROTECT,
        related_name="observations",
        verbose_name="Feature",
    )
    value_number = models.DecimalField(
        max_digits=20,
        decimal_places=8,
        null=True,
        blank=True,
        verbose_name="Numeric Value",
    )
    value_boolean = models.BooleanField(
        null=True,
        blank=True,
        verbose_name="Boolean Value",
    )
    value_choice = models.CharField(
        max_length=255,
        blank=True,
        verbose_name="Choice Value",
    )
    value_text = models.TextField(
        blank=True,
        verbose_name="Text Value",
    )

    class Meta:
        verbose_name = "Observation Feature"
        verbose_name_plural = "Observation Features"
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

        value_fields = {
            FeatureValueType.NUMBER: "value_number",
            FeatureValueType.BOOLEAN: "value_boolean",
            FeatureValueType.CHOICE: "value_choice",
            FeatureValueType.TEXT: "value_text",
        }

        selected_field = value_fields.get(self.feature.value_type)

        if selected_field is None:
            raise ValidationError({
                "feature": "Invalid feature value type."
            })

        for field_name in value_fields.values():
            value = getattr(self, field_name)

            if field_name == selected_field:
                if value is None or value == "":
                    raise ValidationError({
                        field_name: "This field is required."
                    })
            elif value is not None and value != "":
                raise ValidationError({
                    field_name: "This field does not match the feature value type."
                })


class ObservationFeatureImage(BaseImage):
    observation_feature = models.ForeignKey(
        ObservationFeature,
        on_delete=models.CASCADE,
        related_name="images",
        verbose_name="Observation Feature",
    )

    class Meta:
        verbose_name = "Observation Feature Image"
        verbose_name_plural = "Observation Feature Images"

    def __str__(self):
        return f"Image - {self.observation_feature}"


class ObservationFeatureNote(BaseNote):
    observation_feature = models.ForeignKey(
        ObservationFeature,
        on_delete=models.CASCADE,
        related_name="notes",
        verbose_name="Observation Feature",
    )

    class Meta:
        verbose_name = "Observation Feature Note"
        verbose_name_plural = "Observation Feature Notes"

    def __str__(self):
        return self.title
