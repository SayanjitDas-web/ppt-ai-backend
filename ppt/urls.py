from django.urls import path
from .views import GeneratePPTView, MyPPTListView

urlpatterns = [
    path("ppt/generate/", GeneratePPTView.as_view(), name="generate-ppt"),
    path("ppt/my/", MyPPTListView.as_view()),
]
