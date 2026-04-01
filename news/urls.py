from django.urls import path
from .views import home,detail_new

urlpatterns = [
    path('',home,name='home'),
    path('/detail/<int:id>/',detail_new,name='detail')
]