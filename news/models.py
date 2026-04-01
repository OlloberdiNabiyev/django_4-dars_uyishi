from django.db import models



class Category(models.Model):
    name = models.CharField(max_length=100)

    def __str__(self):
        return f'{self.name}'

class News(models.Model):
    title = models.CharField(max_length=50)
    description = models.TextField()
    image = models.ImageField(upload_to='images/')
    created_at = models.DateTimeField(auto_now_add=True)
    published = models.BooleanField(default=True)
    category_id = models.ForeignKey(Category,on_delete=models.CASCADE)

    def __str__(self):
        return f'{self.title}'
