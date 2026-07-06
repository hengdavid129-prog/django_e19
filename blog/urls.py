from django.urls import path
from . import views
from . import about


urlpatterns = [
    path('', views.index, name='index'),
    path('blog/', views.welcome_view, name='welcome'),
    path("search/", views.search),
    path("blog/<str:id>/", views.post_detail),
    path("payment/", views.payment),
    path("about/", about.About.as_view())
]