from django import forms 
from .models import *


class RecruiterForm(forms.ModelForm):
    class Meta:
        model=RecruitersModel
        fields="__all__"
        exclude=['user']


class SeekerForm(forms.ModelForm):
    class Meta:
        model=SeekerModel
        fields="__all__"
        exclude=['user']


class JobForm(forms.ModelForm):
    class Meta:
        model=JobModel
        fields="__all__"
        widgets={
            'deadline':forms.DateInput(attrs={'type':'date'}),
        }
        exclude=['posted_by']


class ApplyForm(forms.ModelForm):
    class Meta:
        model=ApplicationModel
        fields="__all__"
        widgets={
            'applied_at':forms.DateInput(attrs={'type':'date'}),
        }
        exclude=['status', 'apply_by', 'job']