from django import forms
from django.contrib.auth.models import User
from .models import Bb, Rubric
from django import forms
from .models import Document



class DocumentForm(forms.ModelForm):
    class Meta:
        model = Document
        fields = ('file',)






















class BbForm(forms.ModelForm):
    class Meta:
        model = Bb
        fields = ('title', 'content', 'price', 'rubric')
        labels = {
            'title': 'Название товара',
            'content': 'Описание',
            'price': 'Цена',
            'rubric': 'Рубрика',
        }


class RegisterForm(forms.ModelForm):
    password1 = forms.CharField(
        label='Пароль',
        widget=forms.PasswordInput
    )
    password2 = forms.CharField(
        label='Пароль (повторно)',
        widget=forms.PasswordInput
    )

    class Meta:
        model = User
        fields = ('username', 'email', 'first_name', 'last_name')

    def clean(self):
        cleaned_data = super().clean()
        if cleaned_data.get('password1') != cleaned_data.get('password2'):
            self.add_error('password2', 'Пароли не совпадают')
        return cleaned_data





class ImgForm(forms.ModelForm):
    Img = forms.ImageField(
        label='Изображение',
        validators=[validators.FileExtensionValidator(
            allowed_extensions=('jpj', 'png', 'gif'))]
        error_message={
         'invalid_extension': 'Этот формат поддерживается',
        }
    )

    desc = forms.CharField(
        label='Описание',
        widget=forms.widgets.Textarea(),
    )





    class Meta:
        model = Img
        fields = '__all__'












