from django.urls import path
from .views import test_api, upload_file,register,get_history

urlpatterns = [
    path('test/', test_api),
    path('upload/', upload_file),
    #path('api/register/', register),
    path('api/history/', get_history),
]