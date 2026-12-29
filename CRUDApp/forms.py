from . models import CRUDModel
from django import forms
from django.forms import ModelForm

class CRUDForms(forms.ModelForm):
    class Meta:
        fields = ['TheName', 'TheSurname']
        model = CRUDModel
        
class CRUDEmail(forms.Form):

    recipient = forms.EmailField(
        label="Client Email"
    )

    subject = forms.CharField(
        max_length=200,
        label="Subject"
    )

    message = forms.CharField(
        widget=forms.Textarea,
        label="Message"
    )