from django.db import models

# Create your models here.
class Blog(models.Model):
   title=models.CharField(max_length=20,blank=False)
   post=models.TextField(blank=False,null=False)
   image=models.ImageField(upload_to='blog_images/',blank=True,null=True)

   def __str__(self):
      return self.title

class Comment(models.Model):
   comment=models.ForeignKey(Blog,on_delete=models.CASCADE)
   add_comments=models.TextField(blank=True,null=True)

   def __str__(self):
      return self.add_comments
   

