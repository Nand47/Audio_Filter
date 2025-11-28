from django import forms

class AudioUploadForm(forms.Form):
    audio_file = forms.FileField()
    filter_type = forms.ChoiceField(
        choices=[
            ('lowpass', 'Low Pass Filter'),
            ('highpass', 'High Pass Filter'),
            ('bandstop', 'Band Stop Filter'),
        ]
    )
