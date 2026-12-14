from .models import Day, Task , Note
from django import forms


class DayForm(forms.ModelForm):
    class Meta:
        model = Day
        fields = ["date", "day_name","created_by"]
        widgets = {
            "date": forms.DateInput(
                attrs={
                    "type": "date"}
            ),
        }
    def __init__(self, *args, user=None, **kwargs):
     super().__init__(*args, **kwargs)
     self.fields["created_by"].disabled = True
     if user:
        self.fields["created_by"].initial = user
        self.instance.created_by = user

class TaskForm(forms.ModelForm):
    class Meta:
        model= Task
        fields = ['title','time','description','priority','isDone','highlighted','day']

class NoteForm(forms.ModelForm):
    class Meta:
        model = Note
        fields = ["body", "task"]