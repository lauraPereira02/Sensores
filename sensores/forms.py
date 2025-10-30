from django import forms
from . models import Motor, Sensor, SensorMotor, DadosSensor


class MotorForm(forms.ModelForm):
    class Meta:
        model = Motor
        fields = ['Marca', 'Modelo', 'Potencia', 'Descricao']
        labels = {
            'Marca': 'Marca do motor',
            'Modelo': 'Modelo do motor',
            'Potencia': 'Potência do motor',
            'Descricao': 'Descrição do motor'
        }


class SensorForm(forms.ModelForm):
    class Meta:
        model = Sensor
        fields = ['Nome', 'Tipo']
        labels = {
            'Nome': 'Nome do sensor',
            'Tipo': 'Tipo do sensor'
        }


class SensorMotorForm(forms.ModelForm):
    class Meta:
        model = SensorMotor
        fields = ['MotorId', 'SensorId']
        labels = {
            'MotorId': 'Motor',
            'SensorId': 'Sensor'
        }


class DadosSensorForm(forms.ModelForm):
    class Meta:
        model = DadosSensor
        fields = ['DataHora', 'MotorId', 'SensorId', 'Valor']
        labels = {
            'DataHora': 'Data e hora da leitura',
            'MotorId': 'Motor',
            'SensorId': 'Sensor',
            'Valor': 'Valor lido'
        }
