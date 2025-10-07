from django.urls  import path
from . import views

urlpatterns=[path('',views.HomeView.as_view(),name='home'),
             path("calculator/",views.CalculatorView.as_view(),name='calculator'),
             path("bmi/",views.BMIView.as_view(),name='bmi'),
             path("tempareture",views.TemparetureView.as_view(),name = "tempareture")]
