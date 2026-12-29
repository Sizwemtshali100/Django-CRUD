from django.urls import path
from . import views
urlpatterns = [

    path('', views.homePage, name='homePage'),
    path('work/', views.work, name='work'),
    path('Detailspage/<int:id_page>/', views.Detailspage, name='Detailspage'),
    path('email/', views.email, name='email'),
]
