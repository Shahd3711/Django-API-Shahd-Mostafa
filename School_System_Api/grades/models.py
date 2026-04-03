from django.db import models
from students.models import Student
from subjects.models import Subject
class Grade(models.Model):
    student = models.ForeignKey(Student, on_delete=models.CASCADE)
    subject = models.ForeignKey(Subject, on_delete=models.CASCADE)
    score = models.FloatField()
    def __str__(self):
        return f"{self.student.name} - {self.subject.name} - {self.score}"