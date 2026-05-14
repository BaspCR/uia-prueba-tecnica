from django.urls import path
from . import views

urlpatterns = [
    path("", views.index, name="index"),
    path("search/", views.student_search, name="student_search"),
    path("periodos/", views.periodos_list, name="periodos_list"),
    path("update/", views.update_solicitud, name="update_solicitud"),
]