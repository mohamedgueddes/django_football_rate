from django import forms
from django.contrib.auth.models import User
from .models import Team, Player, Match, PlayerRating


# ── Auth forms ──────────────────────────────

class SignupForm(forms.Form):
    username  = forms.CharField(max_length=50, widget=forms.TextInput(attrs={'placeholder': 'Choose a username'}))
    password  = forms.CharField(widget=forms.PasswordInput(attrs={'placeholder': '••••••••'}))
    password2 = forms.CharField(label='Confirm password', widget=forms.PasswordInput(attrs={'placeholder': '••••••••'}))

    def clean_username(self):
        u = self.cleaned_data['username']
        if User.objects.filter(username=u).exists():
            raise forms.ValidationError('Username already taken.')
        if u.lower() == 'admin':
            raise forms.ValidationError('That username is reserved.')
        return u

    def clean(self):
        data = super().clean()
        p1 = data.get('password')
        p2 = data.get('password2')
        if p1 and p2 and p1 != p2:
            raise forms.ValidationError('Passwords do not match.')
        return data


# ── Admin-only forms ─────────────────────────

class TeamForm(forms.ModelForm):
    class Meta:
        model  = Team
        fields = ['name', 'short_name', 'league', 'color']

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        for f in self.fields.values():
            f.widget.attrs['class'] = 'form-input'


class PlayerForm(forms.ModelForm):
    class Meta:
        model  = Player
        fields = ['team', 'name', 'number', 'position', 'nationality']

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        for f in self.fields.values():
            f.widget.attrs['class'] = 'form-input'


class MatchForm(forms.ModelForm):
    class Meta:
        model  = Match
        fields = ['home_team', 'away_team', 'home_goals', 'away_goals', 'date', 'competition']
        widgets = {
            'date': forms.DateInput(attrs={'type': 'date', 'class': 'form-input'}),
        }

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        for name, f in self.fields.items():
            if name != 'date':
                f.widget.attrs['class'] = 'form-input'

    def clean(self):
        data = super().clean()
        if data.get('home_team') == data.get('away_team'):
            raise forms.ValidationError('Home and away teams must be different.')
        return data


# ── User rating form ─────────────────────────

class RatingForm(forms.ModelForm):
    class Meta:
        model  = PlayerRating
        fields = ['rating', 'comment']
        widgets = {
            'rating':  forms.HiddenInput(),
            'comment': forms.TextInput(attrs={
                'class':       'form-input',
                'placeholder': 'Short comment (optional)…',
                'maxlength':   '200',
            }),
        }
