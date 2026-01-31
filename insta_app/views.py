from django.shortcuts import render
from insta_app.serializers import UserSerializer,UserProfileSerializer,PostSerializer,CommentSerializer
from insta_app.models import UserProfile,PostModel,CommentModel
from django.contrib.auth.models import User
from rest_framework.viewsets import ModelViewSet
from rest_framework.response import Response
from rest_framework import authentication,permissions
from rest_framework.decorators import action


# Create your views here.

class UserRegisterView(ModelViewSet):
    serializer_class=UserSerializer
    queryset=User.objects.all()

    def create(self, request, *args, **kwargs):
        serializer=UserSerializer(data=request.data)
        if serializer.is_valid():
            User.objects.create_user(**serializer.validated_data)
            return Response(data=serializer.data)
        else:
            return Response(data=serializer.errors)


class UserProfileView(ModelViewSet):
    authentication_classes=[authentication.TokenAuthentication]
    permission_classes=[permissions.IsAuthenticated]
    serializer_class=UserProfileSerializer
    queryset=UserProfile.objects.all()

    # def perform_create(self, serializer):
    #     serializer.save(user=self.request.user)

    def create(self, request, *args, **kwargs):
        try:
            serializer=UserProfileSerializer(data=request.data)
            if serializer.is_valid():
               user=request.user
               UserProfile.objects.create(user=user,**serializer.validated_data)
               return Response(data=serializer.data)
            else:
                return Response(data=serializer.errors)
        except:
            return Response(data={"msg":"Profile already exists"})
        

    @action(methods=['POST'],detail=True)
    def add_followers(self,request,*args,**kwargs):
        profile_to_follow=UserProfile.objects.get(pk=kwargs.get('pk'))
        user_folllowing=UserProfile.objects.get(user=request.user)
        if profile_to_follow==user_folllowing:
            return Response({"msg":"You cannot follow yourself"})
        else:
            profile_to_follow.followers.add(request.user)
            user_folllowing.following.add(profile_to_follow.user)
            return Response({"msg":"You are now following {}".format(profile_to_follow.user.username)})
        
    @action(methods=['GET'],detail=True)        
    def list_posts(self,request,*args,**kwargs):
        user_profile=UserProfile.objects.get(id=kwargs.get('pk'))
        # posts=user_profile.list_all_posts()
        posts=PostModel.objects.filter(profile=user_profile)
        serializer=PostSerializer(posts,many=True)
        return Response(data=serializer.data)

        
    

class PostView(ModelViewSet):
    authentication_classes=[authentication.TokenAuthentication]
    permission_classes=[permissions.IsAuthenticated]
    serializer_class=PostSerializer
    queryset=PostModel.objects.all()

    def perform_create(self, serializer):
        try:
            user=self.request.user
            id=user.id
            profile=UserProfile.objects.get(user_id=id)
            serializer.save(profile=profile)
        except:
            return Response(data={"msg":"Create your profile first"})           


    @action(methods=['POST'],detail=True)    
    def add_likes(self,request,*args,**kwargs):
        try:

            post=PostModel.objects.get(pk=kwargs.get('pk'))
            post.likes.add(request.user)
            return Response({"msg":"You liked the post"})
        except:
            return Response(data={"msg":"Post does not exist"})
        



    @action(methods=['POST'],detail=True)
    def add_comment(self,request,*args,**kwargs):
        try:
            post=PostModel.objects.get(pk=kwargs.get('pk'))
            user=request.user
            serializer=CommentSerializer(data=request.data)
            if serializer.is_valid():
                CommentModel.objects.create(post=post,user=user,**serializer.validated_data)
                return Response(data=serializer.data)
            else:
                return Response(data=serializer.errors)
        except:
            return Response(data={"msg":"Post does not exist"})




class CommentView(ModelViewSet):
    authentication_classes=[authentication.TokenAuthentication]
    permission_classes=[permissions.IsAuthenticated]
    serializer_class=CommentSerializer
    queryset=CommentModel.objects.all()

    

    