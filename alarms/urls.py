from django.urls import path
from . import views

urlpatterns = [
    path("", views.alarm_list, name="alarm_list"),
    path("add/", views.add_alarm, name="add_alarm"),
    path("edit/<int:pk>/", views.edit_alarm, name="edit_alarm"),
    path("delete/<int:pk>/", views.delete_alarm, name="delete_alarm"),
    path("toggle/<int:pk>/", views.toggle_alarm, name="toggle_alarm"),
]