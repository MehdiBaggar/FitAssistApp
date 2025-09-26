from django import forms
from .models import User

class UserProfileForm(forms.ModelForm):
    class Meta:
        model = User
        fields = ['username', 'email', 'first_name', 'last_name', 'date_of_birth', 'sex', 'height', 'weight',
                  'goal_weight', 'activity_level', 'training_plan', 'training_frequency', 'health_conditions']
