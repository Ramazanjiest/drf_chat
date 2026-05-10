from django.contrib.auth.models import AbstractUser
from django.db import models
from phonenumber_field.modelfields import PhoneNumberField


class UserProfile(AbstractUser):
    age = models.PositiveSmallIntegerField(default=0)
    phone_number = PhoneNumberField(region='KG', default='+996')
    profile_image = models.ImageField(upload_to='profile_image',null=True,blank=True)
    bio = models.TextField(null=True,blank=True)

    class Meta:
        verbose_name = 'Адам'
        verbose_name_plural = 'Адамдар'

class HashTag(models.Model):
    hashtag_name = models.CharField(max_length=50,unique=True)

class Post(models.Model):
    user = models.ForeignKey(UserProfile,on_delete=models.CASCADE,verbose_name='адам ')
    text = models.TextField(null=True,blank=True,verbose_name='текст')
    hashtag = models.ManyToManyField(HashTag, verbose_name='тег #')
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        verbose_name = 'post'
        verbose_name_plural = 'posts'

    def __str__(self):
        return f'{self.user}: {self.text}'

class PostImages(models.Model):
    post = models.ForeignKey(Post,on_delete=models.CASCADE)
    image = models.ImageField(upload_to='post_images')

class PostVideos(models.Model):
    post = models.ForeignKey(Post,on_delete=models.CASCADE)
    video = models.FileField(upload_to='post_videos')

class PostLike(models.Model):
    post = models.ForeignKey(Post,on_delete=models.CASCADE)
    user = models.ForeignKey(UserProfile,on_delete=models.CASCADE)
    like = models.BooleanField(default=False,null=True,blank=True)

class PostComment(models.Model):
    post = models.ForeignKey(Post,on_delete=models.CASCADE)
    user = models.ForeignKey(UserProfile,on_delete=models.CASCADE)
    comment = models.TextField(null=True,blank=True)

class CommentLike(models.Model):
    user = models.ForeignKey(UserProfile,on_delete=models.CASCADE)
    comment = models.ForeignKey(PostComment,on_delete=models.CASCADE)
    like = models.BooleanField(default=False,null=True,blank=True)
    text = models.TextField(null=True,blank=True)

class City(models.Model):
    city_name = models.CharField(max_length=50,unique=True)
    city_url = models.URLField(null=True,blank=True)

class Story(models.Model):
    user = models.ForeignKey(UserProfile,on_delete=models.CASCADE)
    city = models.ManyToManyField(City,null=True,blank=True)
    text = models.TextField(null=True,blank=True)
    image = models.ImageField(upload_to='story_images',null=True,blank=True)
    video = models.FileField(upload_to='story_videos',null=True,blank=True)
    created_at = models.DateTimeField(auto_now_add=True)

class StoryMark(models.Model):
    story = models.ForeignKey(Story,on_delete=models.CASCADE)
    user = models.ForeignKey(UserProfile,on_delete=models.CASCADE)

class History(models.Model):
    user = models.ForeignKey(UserProfile,on_delete=models.CASCADE)
    story = models.ForeignKey(Story,on_delete=models.CASCADE)
    created_at = models.DateTimeField(auto_now_add=True)

class Following(models.Model):
    follower = models.ForeignKey(UserProfile,on_delete=models.CASCADE,related_name='follower')
    following = models.ForeignKey(UserProfile,on_delete=models.CASCADE,related_name='following')

class Group(models.Model):
    group_name = models.CharField(max_length=50,unique=True)
    group_image = models.ImageField(upload_to='group_images',null=True,blank=True)
    owner = models.ForeignKey(UserProfile,on_delete=models.CASCADE)

class GroupMembers(models.Model):
    group = models.ForeignKey(Group,on_delete=models.CASCADE)
    user = models.ForeignKey(UserProfile,on_delete=models.CASCADE)

class GroupChat(models.Model):
    group = models.ForeignKey(Group,on_delete=models.CASCADE)
    member = models.ForeignKey(UserProfile,on_delete=models.CASCADE)
    text = models.TextField(null=True,blank=True)
    image = models.ImageField(upload_to='group_chat_images',null=True,blank=True)
    video = models.FileField(upload_to='group_chat_videos',null=True,blank=True)
    voice = models.FileField(upload_to='group_chat_voices',null=True,blank=True)
    created_at = models.DateTimeField(auto_now_add=True)

class DirectChat(models.Model):
    user1 = models.ForeignKey(UserProfile,on_delete=models.CASCADE,related_name='user1')
    user2 = models.ForeignKey(UserProfile,on_delete=models.CASCADE,related_name='user2')
    text = models.TextField(null=True, blank=True)
    image = models.ImageField(upload_to='group_chat_images', null=True, blank=True)
    video = models.FileField(upload_to='group_chat_videos', null=True, blank=True)
    voice = models.FileField(upload_to='group_chat_voices', null=True, blank=True)
    created_at = models.DateTimeField(auto_now_add=True)
