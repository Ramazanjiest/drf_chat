from django.contrib import admin
from .models import UserProfile,City,HashTag,Post,PostLike,PostComment,PostImages,PostVideos,CommentLike,Following,Story,StoryMark,History,Group,GroupChat,GroupMembers,DirectChat

class PostImageInline(admin.TabularInline):
    model = PostImages
    extra = 1

class PostVideoInline(admin.TabularInline):
    model = PostVideos
    extra = 1

class PostAdmin(admin.ModelAdmin):
    inlines = [PostImageInline, PostVideoInline]

class StoryMarkInline(admin.TabularInline):
    model = StoryMark
    extra = 1

class StoryAdmin(admin.ModelAdmin):
    inlines = [StoryMarkInline]

admin.site.register(UserProfile)
admin.site.register(City)
admin.site.register(Post, PostAdmin)
admin.site.register(PostLike)
admin.site.register(PostComment)
admin.site.register(CommentLike)
admin.site.register(Following)
admin.site.register(Story, StoryAdmin)
admin.site.register(History)
admin.site.register(Group)
admin.site.register(GroupChat)
admin.site.register(GroupMembers)
admin.site.register(HashTag)
admin.site.register(DirectChat)
