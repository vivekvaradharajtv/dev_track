from django.urls import path

from issues import views

urlpatterns = [
    path("issues/", views.issue_view),
    path("reporters/", views.reporters_view),
]
