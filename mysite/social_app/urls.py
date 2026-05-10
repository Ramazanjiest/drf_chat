from django .urls import path,include
from rest_framework import routers
from .views import (UserPofileViewSet, FollowingViewSet, CityViewSet, HashtagViewSet, PostViewSet,
                    PostVideoViewSet, PostCommentViewSet, PostImageViewSet, PostLikeViewSet, CommentLikeViewSet,
                    StoryViewSet,
                    StoryMarkViewSet, HistoryViewSet, GroupViewSet, GroupMembersViewSet, GroupChatViewSet,
                    DirectChatViewSet,RegisterView,CustomLoginView,LogoutView)

router = routers.DefaultRouter()

router.register('user',UserPofileViewSet,basename='user')
router.register('following',FollowingViewSet,basename='following')
router.register('city',CityViewSet,basename='city')
router.register('hashtag',HashtagViewSet,basename='hashtag')
router.register('post',PostViewSet,basename='post')
router.register('video',PostVideoViewSet,basename='video')
router.register('comment',CommentLikeViewSet,basename='comment')
router.register('image',PostImageViewSet,basename='image')
router.register('like',PostLikeViewSet,basename='like')
router.register('group_members',GroupMembersViewSet,basename='group')
router.register('postlike',PostLikeViewSet,basename='postlike')
router.register('follow',FollowingViewSet,basename='follow')
router.register('group_chat_member',GroupChatViewSet,basename='group_chat_member')
router.register('direct_chat',DirectChatViewSet,basename='direct_chat')
router.register('group_chat',GroupChatViewSet,basename='group_chat')
router.register('Story',StoryViewSet,basename='Story')
router.register('StoryMark',StoryMarkViewSet,basename='StoryMark')
router.register('History',HistoryViewSet,basename='History')
router.register('Group',GroupViewSet,basename='Group')
router.register('Post_comment',PostCommentViewSet,basename='Post_comment')

urlpatterns = [
    path('',include(router.urls)),

    path('', include(router.urls)),
    path('register/', RegisterView.as_view(), name='register'),
    path('login/', CustomLoginView.as_view(), name='login'),
    path('logout/', LogoutView.as_view(), name='logout'),
]
