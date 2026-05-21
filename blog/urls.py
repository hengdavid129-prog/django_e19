from django.urls import path
from . import views


urlpatterns = [
    path('blog/', views.welcome_view, name='welcome'),
    path("search/", views.search),
    path("blog/<str:id>/", views.post_detail),
    path("payment", views.payment)
]