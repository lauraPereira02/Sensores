from django.urls import path
from . views import (
    MotorListView, MotorCreateView, MotorUpdateView, MotorDeleteView,
    SensorListView, SensorCreateView, SensorUpdateView, SensorDeleteView,
    SensorMotorListView, SensorMotorCreateView, SensorMotorUpdateView, SensorMotorDeleteView,
    DadosSensorListView, DadosSensorCreateView, DadosSensorUpdateView, DadosSensorDeleteView
)

urlpatterns = [

    path('motores/', MotorListView.as_view(), name='motor_list'),
    path('motores/novo/', MotorCreateView.as_view(), name='motor_create'),
    path('motores/editar/<int:pk>/', MotorUpdateView.as_view(), name='motor_update'),
    path('motores/excluir/<int:pk>/', MotorDeleteView.as_view(), name='motor_delete'),

    path('sensores/', SensorListView.as_view(), name='sensor_list'),
    path('sensores/novo/', SensorCreateView.as_view(), name='sensor_create'),
    path('sensores/editar/<int:pk>/', SensorUpdateView.as_view(), name='sensor_update'),
    path('sensores/excluir/<int:pk>/', SensorDeleteView.as_view(), name='sensor_delete'),

    path('sensor-motores/', SensorMotorListView.as_view(), name='sensormotor_list'),
    path('sensor-motores/novo/', SensorMotorCreateView.as_view(), name='sensormotor_create'),
    path('sensor-motores/editar/<int:pk>/', SensorMotorUpdateView.as_view(), name='sensormotor_update'),
    path('sensor-motores/excluir/<int:pk>/', SensorMotorDeleteView.as_view(), name='sensormotor_delete'),

    path('dados-sensores/', DadosSensorListView.as_view(), name='dadossensor_list'),
    path('dados-sensores/novo/', DadosSensorCreateView.as_view(), name='dadossensor_create'),
    path('dados-sensores/editar/<int:pk>/', DadosSensorUpdateView.as_view(), name='dadossensor_update'),
    path('dados-sensores/excluir/<int:pk>/', DadosSensorDeleteView.as_view(), name='dadossensor_delete'),
]
