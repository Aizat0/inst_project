from rest_framework import serializers
from .models import (UserProfile, Follow, City, HashTag, Post,
                     PostLike, PostContent, ReviewLike, Review,
                     PostHashTag, Comment, CommentLike, Story,
                     Save, SaveItem, Chat, Message)
from rest_framework_simplejwt.tokens import RefreshToken
from django.contrib.auth import authenticate


class UserSerializer(serializers.ModelSerializer):
    class Meta:
        model = UserProfile
        fields = ('username', 'email', 'password', 'first_name', 'last_name',
                  'age', 'phone_number', 'date_register')
        extra_kwargs = {'password': {'write_only': True}}

    def create(self, validated_data):
        user = UserProfile.objects.create_user(**validated_data)
        return user

    def to_representation(self, instance):
        refresh = RefreshToken.for_user(instance)
        return {
            'user': {
                'username': instance.username,
                'email': instance.email,
            },
            'access': str(refresh.access_token),
            'refresh': str(refresh),
        }


class LoginSerializer(serializers.Serializer):
    username = serializers.CharField()
    password = serializers.CharField(write_only=True)

    def validate(self, data):
        user = authenticate(**data)
        if user and user.is_active:
            return user
        raise serializers.ValidationError("Неверные учетные данные")

    def to_representation(self, instance):
        refresh = RefreshToken.for_user(instance)
        return {
            'user': {
                'username': instance.username,
                'email': instance.email,
            },
            'access': str(refresh.access_token),
            'refresh': str(refresh),
        }

class UserProfileSerializer(serializers.ModelSerializer):
    class Meta:
        model = UserProfile
        fields = '__all__'

class UserProfileSimpleSerializer(serializers.ModelSerializer):
    class Meta:
        model = UserProfile
        fields = ['first_name', 'last_name']

class FollowListSerializer(serializers.ModelSerializer):
    follower = UserProfileSimpleSerializer(many=True, read_only=True)
    class Meta:
        model = Follow
        fields = ['follower']

class FollowDetailSerializer(serializers.ModelSerializer):
    following = UserProfileSimpleSerializer(many=True, read_only=True)
    follower = UserProfileSimpleSerializer(many=True, read_only=True)
    class Meta:
        model = Follow
        fields = ['follower', 'following', 'created_date']


class CitySerializer(serializers.ModelSerializer):
    class Meta:
        model = City
        fields = ['city_name']

class HashTagSerializer(serializers.ModelSerializer):
    class Meta:
        model = HashTag
        fields = ['hashtag_name']

class PostListSerializer(serializers.ModelSerializer):
    user = UserProfileSimpleSerializer(read_only=True)
    city = CitySerializer(read_only=True)
    hashtag = HashTagSerializer(read_only=True, many=True)
    class Meta:
        model = Post
        fields = ['user', 'city', 'hashtag']

class PostLikeSerializer(serializers.ModelSerializer):
    class Meta:
        model = PostLike
        fields = '__all__'

class PostContentSerializer(serializers.ModelSerializer):
    class Meta:
        model = PostContent
        fields = ['content']

class ReviewSerializer(serializers.ModelSerializer):
    class Meta:
        model = Review
        fields = '__all__'

class ReviewLikeSerializer(serializers.ModelSerializer):
    class Meta:
        model = ReviewLike
        fields = '__all__'

class PostHashTagSerializer(serializers.ModelSerializer):
    class Meta:
        model = PostHashTag
        fields = '__all__'

class CommentListSerializer(serializers.ModelSerializer):
    user = UserProfileSimpleSerializer(read_only=True)
    class Meta:
        model = Comment
        fields = ['user', 'text']

class CommentDetailSerializer(serializers.ModelSerializer):
    class Meta:
        model = Comment
        fields = ['post', 'user', 'text', 'parent', 'created_at']

class CommentLikeSerializer(serializers.ModelSerializer):
    class Meta:
        model = CommentLike
        fields = '__all__'

class StorySerializer(serializers.ModelSerializer):
    class Meta:
        model = Story
        fields = '__all__'

class SaveSerializer(serializers.ModelSerializer):
    class Meta:
        model = Save
        fields = '__all__'

class SaveItemSerializer(serializers.ModelSerializer):
    class Meta:
        model = SaveItem
        fields = '__all__'

class ChatSerializer(serializers.ModelSerializer):
    class Meta:
        model = Chat
        fields = '__all__'

class MessageSerializer(serializers.ModelSerializer):
    class Meta:
         model = Message
         fields = '__all__'

class PostDetailSerializer(serializers.ModelSerializer):
    user = UserProfileSimpleSerializer(read_only=True)
    city = CitySerializer(read_only=True)
    hashtag = HashTagSerializer(read_only=True, many=True)
    post_content = PostContentSerializer(read_only=True, many=True)
    post_comments = CommentListSerializer(read_only=True, many=True)
    class Meta:
        model = Post
        fields = ['id', 'user', 'city', 'hashtag', 'description', 'created_date', 'post_content', 'post_comments']
