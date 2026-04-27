from Hospital.Hospitalapp.models import contact



def Contactform(forms.ModelForm):
    class Meta:
        model=contact
        fields=['name', 'email', 'subject', 'message']

