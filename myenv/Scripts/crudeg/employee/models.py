from django.db import models

class Employee(models.Model):
    eid = models.CharField(max_length=200)
    ename = models.CharField(max_length=200)
    eemail = models.EmailField()
    econtact = models.CharField(max_length=200)

    def __str__(self):
        return f"{self.eid}{self.ename}{self.eemail}{self.econtact}"

