from django.contrib import admin
from django.urls import path,include
from django.http import HttpResponse

urlpatterns = [
    path('', lambda request: HttpResponse("Welcome Home")),

    path('admin/', admin.site.urls),
    # web application end points
    path('students/',include('students.urls')),


    #API EndPoints 
    path('api/v1/',include('api.urls'))


]

