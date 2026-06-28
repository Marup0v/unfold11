from django import forms




from django import forms

class AloqaForm(forms.Form):
    ism = forms.CharField(max_length=100, label="Ismingiz")
    email = forms.EmailField(label="Elektron pochta")
    telefon = forms.CharField(max_length=20, label="Telefon raqamingiz")


