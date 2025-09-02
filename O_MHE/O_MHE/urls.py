"""
URL configuration for O_MHE project.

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
from django.urls import path,re_path
from O_MHE_CKA3KA import views

urlpatterns = [
    path('', views.main),
    path('about', views.about),
    re_path(r'^contacts', views.contacts),
    path('users',views.users ,kwargs={"username":"Ivan", "article_id":"238 УК РФ"})
]
