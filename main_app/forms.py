from .models import Day, Task , Note
from django import forms

class DayForm(forms.ModelForm):
    class Meta:
        model = Day
        fields = ["date", "day_name","created_by"]
        widgets = {
            "date": forms.DateInput(
                attrs={
                    "type": "date"},
            ),
        "day_name": forms.Select(
                attrs={
                    "class": "form-control"},
            ) ,
        "created_by": forms.Select(
                attrs={
                    "class": "form-control"},
            )            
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
        fields = ['title','time','description','priority','isDone','highlighted','day','created_by']
        widgets = { "description": forms.Textarea(),
                    "time": forms.TimeInput(
                        attrs={
                            "type": "time"}
                    ),
                    "priority": forms.Select(
                        attrs={
                        "class": "form-control"}
                    ),
                    "day": forms.Select(
                        attrs={
                        "class": "form-control"}
                    ),
                    "created_by": forms.Select(
                        attrs={
                        "class": "form-control"}
                    )
                }
    def __init__(self, *args, user=None, **kwargs):
     super().__init__(*args, **kwargs)
     self.fields["created_by"].disabled = True
     if user:
      self.fields["created_by"].initial = user
      self.instance.created_by = user
     if user:
            self.fields["created_by"].initial = user
            self.instance.created_by = user
            self.fields["day"].queryset = Day.objects.filter(created_by=user)
    

class NoteForm(forms.ModelForm):
    class Meta:
        model = Note
        fields = ["body", "task",'created_by']
        widgets = {          "body": forms.Textarea(),
                            "task": forms.Select(
                                attrs={
                                    "class": "form-control"}
                            ),
                             "created_by": forms.Select(
                            attrs={
                            "class": "form-control"}
                                )
                            }
    def __init__(self, *args, user=None, **kwargs):
     super().__init__(*args, **kwargs)
     self.fields["created_by"].disabled = True
     if user:
        self.fields["created_by"].initial = user
        self.instance.created_by = user
        self.fields["task"].queryset = Task.objects.filter(created_by=user)


