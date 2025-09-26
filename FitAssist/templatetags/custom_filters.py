
from django import template
from exercises.models import Exercise

register = template.Library()

@register.filter(name='filter_by_muscle')
def filter_by_muscle(exercises, muscle):
    return exercises.filter(target_muscle=muscle)
