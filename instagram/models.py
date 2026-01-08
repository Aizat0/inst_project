from django.db import models
from django.contrib.auth.models import AbstractUser
from phonenumber_field.modelfields import PhoneNumberField
from phonenumbers.carrier import name_for_number


class UserProfile(AbstractUser):
    user_photo = models.ImageField(upload_to='user_photo/', null=True, blank=True)
    phone_number = PhoneNumberField(null=True, blank=True)
    age = models.PositiveSmallIntegerField(null=True, blank=True)
    is_official = models.BooleanField(default=False)
    user_network = models.URLField(null=True, blank=True)
    description = models.TextField()
    date_register = models.DateField(auto_now_add=True)

    def __str__(self):
        return f'{self.first_name},{self.last_name}'

class Follow(models.Model):
    following = models.ForeignKey(UserProfile, on_delete=models.CASCADE, related_name='user_following')
    follower = models.ForeignKey(UserProfile, on_delete=models.CASCADE, related_name='follower_user')
    created_date = models.DateField(auto_now_add=True)

class City(models.Model):
    city_name = models.CharField(max_length=42)


class HashTag(models.Model):
    hashtag_name = models.CharField(max_length=64)


class Post(models.Model):
    user = models.ForeignKey(UserProfile, on_delete=models.CASCADE)
    city = models.ForeignKey(City, on_delete=models.CASCADE)
    hashtag = models.ManyToManyField(HashTag, through='PostHashTag')
    description = models.TextField()
    created_date = models.DateField(auto_now_add=True)

class PostHashTag(models.Model):
    post = models.ForeignKey(Post, on_delete=models.CASCADE)
    hashtag = models.ForeignKey(HashTag, on_delete=models.CASCADE)

class PostContent(models.Model):
    post = models.ForeignKey(Post, on_delete=models.CASCADE, related_name='post_content')
    content = models.FileField()


class Comment(models.Model):
    post = models.ForeignKey(Post, on_delete=models.CASCADE, related_name='post_comments')
    user = models.ForeignKey(UserProfile, on_delete=models.CASCADE)
    text = models.TextField()
    parent = models.ForeignKey('self', on_delete=models.CASCADE, null=True, blank=True)
    created_at = models.DateTimeField(auto_now_add=True)

class CommentLike(models.Model):
    user = models.ForeignKey(UserProfile, on_delete=models.CASCADE)
    comment = models.ForeignKey(Comment, on_delete=models.CASCADE)
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        unique_together = ('user', 'comment')

class Story(models.Model):
    user = models.ForeignKey(UserProfile, on_delete=models.CASCADE)
    image = models.ImageField(upload_to='story_image/', null=True, blank=True)
    video = models.FileField(upload_to='story_video/', null=True, blank=True)
    created_at = models.DateTimeField(auto_now_add=True)


class PostLike(models.Model):
    user = models.ForeignKey(UserProfile, on_delete=models.CASCADE)
    post = models.ForeignKey(Post, on_delete=models.CASCADE, related_name='post_like')
    like = models.BooleanField(default=False)

    class Meta:
        unique_together = ('user', 'post')

class Review(models.Model):
    post = models.ForeignKey(Post, on_delete=models.CASCADE, related_name='post_review')
    user = models.ForeignKey(UserProfile, on_delete=models.CASCADE)
    parent = models.ForeignKey('self', on_delete=models.CASCADE, null=True, blank=True)
    comment = models.TextField()
    create_date = models.DateField(auto_now_add=True)


class ReviewLike(models.Model):
    review = models.ForeignKey(Review, on_delete=models.CASCADE, related_name='review_like')
    users = models.ForeignKey(UserProfile, on_delete=models.CASCADE)
    like = models.BooleanField(default=False)


class Save(models.Model):
    user = models.ForeignKey(UserProfile, on_delete=models.CASCADE)

class SaveItem(models.Model):
    post = models.ForeignKey(Post, on_delete=models.CASCADE)
    save_posts = models.ForeignKey(Save, on_delete=models.CASCADE)
    created_date = models.DateField(auto_now_add=True)


class Chat(models.Model):
    person = models.ManyToManyField(UserProfile)
    created_date = models.DateField(auto_now_add=True)

class Message(models.Model):
    chat = models.ForeignKey(Chat, on_delete=models.CASCADE)
    author = models.ForeignKey(UserProfile, on_delete=models.CASCADE)
    image = models.ImageField(upload_to='image_message/', null=True, blank=True)
    text = models.TextField(null=True, blank=True)
    video = models.FileField(upload_to='videos', null=True, blank=True)
    created_date = models.DateTimeField(auto_now_add=True)