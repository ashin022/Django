from django import forms

class SigninForm(forms.Form):
    username = forms.CharField(label='Username', max_length=100,required=True,widget=forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'Enter your username'}))
    error_messages = {'required': 'Please enter your username.'}
    password = forms.CharField(label='Password', max_length=100, required=True, widget=forms.PasswordInput(attrs={'class': 'form-control', 'placeholder': 'Enter your password'}))
    error_messages = {'required': 'Please enter your password.'}