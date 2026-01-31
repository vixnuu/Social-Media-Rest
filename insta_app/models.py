from django.db import models
from django.contrib.auth.models import User


# Create your models here.
class UserProfile(models.Model):
    user=models.OneToOneField(User,on_delete=models.CASCADE)
    profile_pic=models.ImageField(upload_to='profile_pics')
    bio=models.TextField(max_length=500)
    dob=models.DateField()
    gender=models.CharField(max_length=10)
    followers=models.ManyToManyField(User,related_name='followers')
    following=models.ManyToManyField(User,related_name='following')

    def followers_count(self):
        return self.followers.count()
    def following_count(self):
        return self.following.count()
    def followers_list(self):
        return [user.username for user in self.followers.all()]
    def following_list(self):
        return [user.username for user in self.following.all()]
    def post_count(self):
        return PostModel.objects.filter(profile=self).count()
    def list_all_posts(self):
        return self.postmodel_set.all()



class PostModel(models.Model):
    profile=models.ForeignKey(UserProfile,on_delete=models.CASCADE)
    file=models.FileField(upload_to='posts')
    caption=models.TextField(max_length=300)
    likes=models.ManyToManyField(User,related_name='liked_posts')
    created_at=models.DateTimeField(auto_now_add=True)
    
    def likes_count(self):
        return self.likes.count()
    
    def liked_users(self):
        return [user.username for user in self.likes.all()]
    
    def comments_count(self):
        return self.commentmodel_set.count()
    
    def list_all_comments(self):
        return [comment.comment for comment in self.commentmodel_set.all()]
    
    def commented_users(self):
        return [comment.user.username for comment in self.commentmodel_set.all()]
    

class CommentModel(models.Model):
    post=models.ForeignKey(PostModel,on_delete=models.CASCADE)
    user=models.ForeignKey(User,on_delete=models.CASCADE)
    comment=models.TextField(max_length=300)
    created_at=models.DateTimeField(auto_now_add=True)
