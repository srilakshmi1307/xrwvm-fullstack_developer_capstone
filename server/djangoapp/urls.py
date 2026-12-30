
from django.urls import path
from django.conf.urls.static import static
from django.conf import settings
from . import views

app_name = 'djangoapp'

urlpatterns = [
    path('register', views.registration, name='register'),
    path('login', views.login_user, name='login'),
    path('logout', views.logout_request, name='logout'),
    path('get_cars', views.get_cars, name='getcars'),
    path('get_dealers', views.get_dealers, name='get_dealers'),
    path(
        'get_dealers/<str:state>',
        views.get_dealers_by_state,
        name='get_dealers_by_state',
    ),
    path('dealer/<int:id>', views.get_dealer, name='dealer'),
    path('reviews/dealer/<int:id>', views.get_reviews, name='reviews'),
    path('add_review', views.add_review, name='add_review'),
] + static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)
