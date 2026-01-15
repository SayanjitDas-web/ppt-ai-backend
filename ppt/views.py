from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status
from django.db import transaction
from rest_framework.generics import ListAPIView
from .models import PPT, Slide, Content, Image
from .serializers import PPTSerializer
from .services.gemini import generate_ppt


class GeneratePPTView(APIView):
    """
    POST:
    {
        "prompt": "Create slides about Kubernetes with diagrams"
    }
    """

    def post(self, request):
        prompt = request.data.get("prompt")

        if not prompt:
            return Response(
                {"error": "prompt is required"},
                status=status.HTTP_400_BAD_REQUEST
            )

        try:
            ai_data = generate_ppt(prompt)
        except Exception as e:
            return Response(
                {"error": "AI generation failed", "detail": str(e)},
                status=status.HTTP_500_INTERNAL_SERVER_ERROR
            )

        with transaction.atomic():
            ppt = PPT.objects.create(
                title=ai_data.get("title", "AI Generated PPT"),
                prompt=prompt,
                owner=request.user
            )

            for slide_data in ai_data.get("slides", []):

                slide = Slide.objects.create(
                    ppt=ppt,
                    title=slide_data.get("title", ""),
                    sub_title=slide_data.get("subtitle", ""),
                    layout=slide_data.get("layout", 0)
                )

                # -------- Save Contents --------
                for content in slide_data.get("contents", []):
                    Content.objects.create(
                        slide=slide,
                        text=content.get("text", ""),
                        c_type=content.get("tag", "p")
                    )

                # -------- Save Images --------
                for img in slide_data.get("images", []):
                    Image.objects.create(
                        slide=slide,
                        name=img.get("name", "Graphic"),
                        html=img.get("html", ""),
                        style=img.get("style", "normal")
                    )

        serializer = PPTSerializer(ppt)
        return Response(serializer.data, status=status.HTTP_201_CREATED)

class MyPPTListView(ListAPIView):
    serializer_class = PPTSerializer

    def get_queryset(self):
        return PPT.objects.filter(owner=self.request.user)