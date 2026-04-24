from .views import hello_world, home
from django.urls import path
urlpatterns = [
    path('blog/', home, name='home'),
    path('', hello_world, name='hello_world'),
]