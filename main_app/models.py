from django.db import models
from django.contrib.auth import get_user_model

# Create your models here.

class Day (models.Model):
    class Meta:
        db_table='day'
        ordering=['date']
    
    class Name_day(models.IntegerChoices):
     SUNDAY=1, 'Sunday'
     MONDAY=2, 'Monday'
     TUESDAY=3, 'Tuesday'
     WEDNESDAY=4, 'Wednesday'
     THURSDAY=5, 'Thursday'
     FRIDAY=6, 'Friday'
     SATURDAY=7, 'Saturday'
    
    date=models.DateField()
    day_name=models.IntegerField(
    choices=Name_day.choices,
 )
    created_by = models.ForeignKey(get_user_model(),on_delete=models.CASCADE,related_name='days_created')
    def __str__(self):
     return f'{self.date}'
    @property
    def progress_percentage(self):
            total = self.tasks.count()
            if not total:
                return 0.0
            completed = self.tasks.filter(is_completed=True).count()
            return round((completed / total) * 100, 1)

class Task (models.Model):
    class Meta:
        db_table='task'
        ordering=['time']
     
    class Priority(models.IntegerChoices):
        LOW=1, 'Low'
        MEDIUM=2, 'Medium'
        HIGH=3, 'High'
      
    title=models.CharField( max_length=80,null=False)
    time=models.TimeField()
    description=models.CharField(max_length=250, null=False)
    priority=models.IntegerField(
            choices=Priority.choices,
         )
    isDone=models.BooleanField(default=False)
    highlighted=models.BooleanField(default=False)
    created_by = models.ForeignKey(get_user_model(),on_delete=models.CASCADE,related_name='tasks_created')
    day=models.ForeignKey(Day,on_delete=models.CASCADE,related_name='tasks')
    def __str__(self):
        return f'{self.title}'

class Note(models.Model):
    body=models.CharField(max_length=200, null=False)
    created_by = models.ForeignKey(get_user_model(),on_delete=models.CASCADE,related_name='notes_created')
    task=models.ForeignKey(Task,on_delete=models.CASCADE,related_name='notes')


