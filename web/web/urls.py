from django.contrib import admin
from django.urls import path
from webapp import views

urlpatterns = [
    path('admin/', admin.site.urls),
    path('', views.main, name='main'),
    path('edit/<int:partner_id>/', views.edit_partner, name='edit_partner'),
    path('add-partner/', views.add_partner, name='add_partner'),
    path('history/<int:partner_id>/', views.history, name='history'),
    path('method/', views.method, name='method')
]
