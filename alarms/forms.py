from django import forms
from .models import Alarm


class AlarmForm(forms.ModelForm):
    class Meta:
        model = Alarm
        fields = "__all__"

        widgets = {
            "time": forms.TimeInput(
                attrs={
                    "type": "time",
                    "class": "form-control"
                }
            ),
            "label": forms.TextInput(
                attrs={
                    "class": "form-control",
                    "placeholder": "Alarm Label"
                }
            ),
            "snooze": forms.NumberInput(
                attrs={
                    "class": "form-control"
                }
            ),
        }