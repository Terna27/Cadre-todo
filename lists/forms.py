from django import forms
from .models import TodoList, Item

class TodoListForm(forms.ModelForm):
    class Meta:
        model = TodoList
        fields = ["name"]

class ItemForm(forms.ModelForm):
    class Meta:
        model = Item
        fields = ["text"]