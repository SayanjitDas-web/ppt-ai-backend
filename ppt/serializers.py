from rest_framework import serializers
from .models import PPT, Slide, Content, Image


class ImageSerializer(serializers.ModelSerializer):
    class Meta:
        model = Image
        fields = ["id", "name", "html", "style"]


class ContentSerializer(serializers.ModelSerializer):
    class Meta:
        model = Content
        fields = ["id", "text", "c_type"]


class SlideSerializer(serializers.ModelSerializer):
    contents = ContentSerializer(many=True, read_only=True)
    images = ImageSerializer(many=True, read_only=True)

    class Meta:
        model = Slide
        fields = [
            "id",
            "title",
            "sub_title",
            "layout",
            "contents",
            "images",
        ]


class PPTSerializer(serializers.ModelSerializer):
    slides = SlideSerializer(many=True, read_only=True)

    class Meta:
        model = PPT
        fields = ["id", "title", "prompt", "slides", "created_at"]
