from django.urls import path
from . import views

urlpatterns = [
    path("", views.index , name="index"),
    path("maker/", views.maker, name="maker"),
    path("about/", views.about, name="about"),
    path("cvform/", views.cvform, name="cvform"),
    path("portfolioform/", views.portfolioform, name="portfolioform"),
    path("templates/", views.templates, name="templates"),
    path("cv1/", views.cv1, name="cv1"),
    path("cv2/", views.cv2, name="cv2"),
    path("cv3/", views.cv3, name="cv3"),
    path("cv4/", views.cv4, name="cv4"),
    path("templates_page/", views.templates_page, name="templates_page"),
    path("cv1render/", views.cv1render, name="cv1render"),
    path("cv2render/", views.cv2render, name="cv2render"),
    path("cv3render/", views.cv3render, name="cv3render"),
    path("cv4render/", views.cv4render, name="cv4render"),


]