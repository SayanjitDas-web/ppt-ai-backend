from django.db import models
from django.db.models import IntegerChoices
from django.conf import settings


# -------------------------
# Layout Choices
# -------------------------
class Layout(IntegerChoices):
    DEFAULT = 0, "default"
    BOX = 1, "box"


# -------------------------
# PPT Model
# -------------------------
class PPT(models.Model):
    title = models.CharField(max_length=200)
    prompt = models.TextField()
    owner = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.CASCADE,
        related_name="ppts"
    )
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.title

# -------------------------
# Slide Model
# -------------------------
class Slide(models.Model):
    ppt = models.ForeignKey(
        PPT,
        related_name="slides",
        on_delete=models.CASCADE
    )
    title = models.CharField(max_length=225)
    sub_title = models.CharField(max_length=225)
    layout = models.IntegerField(
        choices=Layout.choices,
        default=Layout.DEFAULT
    )

    def __str__(self):
        return self.title


# -------------------------
# Content Type Choices (HTML Tags)
# -------------------------
class ContentType(models.TextChoices):
    H1 = "h1", "Heading 1"
    H2 = "h2", "Heading 2"
    P = "p", "Paragraph"
    LI = "li", "List Item"
    CODE = "code", "Code"
    SPAN = "span", "Span"


# -------------------------
# Content Model
# -------------------------
class Content(models.Model):
    text = models.TextField()
    c_type = models.CharField(
        max_length=20,
        choices=ContentType.choices
    )
    slide = models.ForeignKey(
        Slide,
        related_name="contents",
        on_delete=models.CASCADE
    )

    def __str__(self):
        return self.text[:50]


# -------------------------
# Image Model (HTML Graphics)
# -------------------------
class Image(models.Model):
    name = models.CharField(max_length=100)
    html = models.TextField()     # Generated HTML graphic
    style = models.TextField()    # Inline style or variant
    slide = models.ForeignKey(
        Slide,
        related_name="images",
        on_delete=models.CASCADE
    )

    def __str__(self):
        return self.name
