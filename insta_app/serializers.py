from rest_framework import serializers
from django.contrib.auth.models import User
from insta_app.models import UserProfile,PostModel,CommentModel



class UserSerializer(serializers.ModelSerializer):
    class Meta:
        model=User
        fields=['id','username','email','password']


class CommentSerializer(serializers.ModelSerializer):
    post=serializers.CharField(read_only=True)
    user=serializers.CharField(read_only=True)
    comment=serializers.CharField()
    class Meta:
        model=CommentModel
        fields=['post','user','comment']

class PostSerializer(serializers.ModelSerializer):
    id=serializers.IntegerField(read_only=True)
    likes_count=serializers.IntegerField(read_only=True)
    liked_users=serializers.CharField(read_only=True)
    comments_count=serializers.IntegerField(read_only=True)
    list_all_comments=CommentSerializer(many=True,read_only=True)
    class Meta:
         model=PostModel
         fields=['id','file','caption','likes_count','liked_users','comments_count','list_all_comments','commented_users']




    




class UserProfileSerializer(serializers.ModelSerializer):
    id = serializers.IntegerField(read_only=True)
    user = serializers.CharField(read_only=True)
    followers_count=serializers.IntegerField(read_only=True)
    following_count=serializers.IntegerField(read_only=True)
    followers_list=serializers.CharField(read_only=True)
    following_list=serializers.CharField(read_only=True)
    post_count=serializers.IntegerField(read_only=True)
    list_all_posts=PostSerializer(many=True,read_only=True)

    class Meta:
        model = UserProfile
        fields = ['id','user','profile_pic','bio','dob','gender','followers_count','following_count','followers_list','following_list','post_count','list_all_posts']        

   



         
