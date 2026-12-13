from django.db import models
from django.contrib.auth import get_user_model

# Create your models here.

class Day (models.Model):
    class Meta:
        db_table='day'
        ordering=['date']
    date=models.DateField()
    class Name_day(models.IntegerChoices):
     SUNDAY=1, 'Sunday',
     MONDAY=2, 'Monday',
     TUESDAY=3, 'Tuesday',
     WEDNESDAY=4, 'Wednesday',
     THURSDAY=5, 'Thursday',
     FRIDAY=6, 'Friday',
     SATURDAY=7, 'Saturday'
    
    day_name=models.IntegerField(
    choices=Name_day.choices,
 )
    created_by = models.ForeignKey(get_user_model(),on_delete=models.CASCADE,related_name='days_created')
@property
def progress_percentage(self):
        total = self.tasks.count()
        if not total:
            return 0.0
        completed = self.tasks.filter(is_completed=True).count()
        return round((completed / total) * 100, 1)

