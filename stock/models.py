from django.db import models


class Conf(models.Model):
    name = models.CharField(max_length=200, default='Beralves')
    PURCHASE = models.BigIntegerField(default=240000)
    SELLS = models.BigIntegerField(default=288000)
    II = models.FloatField(default=0.065)
    IS = models.FloatField(default=0.07)
    IRT = models.FloatField(default=0)
    IV = models.FloatField(default=0.1)
    EXP = models.FloatField(default=0.2)
    PP = models.FloatField(default=0.1)
    Manager = models.FloatField(default=0.2)
    Sellers = models.FloatField(default=0.1)

    def __str__(self):
        return self.name
    

class Good(models.Model):
    name = models.CharField(max_length=200)

    def __str__(self):
        return self.name
    
    class Meta:
        ordering = ['name']
    
class incoming(models.Model):
    date = models.DateField(auto_now_add=False)
    good = models.ForeignKey(Good, on_delete=models.SET_NULL, null=True)
    quantity = models.FloatField(default=1)
    purchase = models.FloatField(default=0)
    sell_price = models.FloatField(default=0)

    class Meta:
        ordering = ['-date']

    def __str__(self):
        return f'{self.date} - {self.good.name}'
    

class Expense(models.Model):
    date = models.DateField(auto_now_add=False)
    description = models.CharField(max_length=200)
    value = models.FloatField(default=0)

    def __str__(self):
        return self.description