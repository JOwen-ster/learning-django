from django import forms

from models import Reservation

class ReservationForm(forms.ModelForm):
    class Meta:
        Model = Reservation
        fields = '__all__'
