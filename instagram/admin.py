from django.contrib import admin
from .models import (UserProfile, Follow, City, HashTag, Post,
                     PostLike, PostContent, ReviewLike, Review,
                     PostHashTag, Comment, CommentLike, Story,
                     Save, SaveItem, Chat, Message)


class HashTageInline(admin.TabularInline):
    model = PostHashTag
    extra = 1

class PostAdmin(admin.ModelAdmin):
    inlines = [HashTageInline]


admin.site.register(UserProfile)
admin.site.register(Follow)
admin.site.register(City)
admin.site.register(HashTag)
admin.site.register(Post, PostAdmin)
admin.site.register(PostLike)
admin.site.register(PostContent)
admin.site.register(Review)
admin.site.register(ReviewLike)
admin.site.register(Comment)
admin.site.register(CommentLike)
admin.site.register(Story)
admin.site.register(Save)
admin.site.register(SaveItem)
admin.site.register(Chat)
admin.site.register(Message)



