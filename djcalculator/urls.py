"""
URL configuration for djcalculator project.

The `urlpatterns` list routes URLs to views. For more information please see:
    https://docs.djangoproject.com/en/5.2/topics/http/urls/
Examples:
Function views
    1. Add an import:  from my_app import views
    2. Add a URL to urlpatterns:  path('', views.home, name='home')
Class-based views
    1. Add an import:  from other_app.views import Home
    2. Add a URL to urlpatterns:  path('', Home.as_view(), name='home')
Including another URLconf
    1. Import the include() function: from django.urls import include, path
    2. Add a URL to urlpatterns:  path('blog/', include('blog.urls'))
"""
from django.contrib import admin
from django.urls import path
from operations.views import AdditionView,MultiplicationView,SubstractionView,DivisionView,CubeView,FactoralView

urlpatterns = [
    path('admin/', admin.site.urls),
    path("add/",AdditionView.as_view()),
    path("multiply/",MultiplicationView.as_view()),
    path("sub/",SubstractionView.as_view()),
    path("div/",DivisionView.as_view()),
    path("cube/",CubeView.as_view()),
    path("fact/",FactoralView.as_view()),

]
