from django.urls import path, include
from rest_framework import routers
from .views import (UserProfileViewSet, FollowListAPIView, FollowDetailAPIView, CityViewSet, HashTagViewSet,
                    PostListAPIView, PostDetailAPIView,
                    PostLikeViewSet, PostContentViewSet, ReviewLikeViewSet, ReviewViewSet,
                    PostHashTagViewSet, CommentListAPIView, CommentDetailAPIView, CommentLikeViewSet, StoryViewSet,
                    SaveViewSet, SaveItemViewSet, ChatViewSet, MessageViewSet, RegisterView, CustomLoginView,
                    LogoutView)

router = routers.SimpleRouter()
router.register(r'user', UserProfileViewSet)
router.register(r'city', CityViewSet)
router.register(r'hashtag', HashTagViewSet)
router.register(r'post_like', PostLikeViewSet)
router.register(r'post_content', PostContentViewSet)
router.register(r'review_like', ReviewLikeViewSet)
router.register(r'review', ReviewViewSet)
router.register(r'post_hashtag', PostHashTagViewSet)
router.register(r'comment_like', CommentLikeViewSet)
router.register(r'story', StoryViewSet)
router.register(r'save', SaveViewSet)
router.register(r'save_item', SaveItemViewSet)
router.register(r'chat', ChatViewSet)
router.register(r'message', MessageViewSet)


urlpatterns = [
    path('', include(router.urls)),
    path('register/', RegisterView.as_view(), name='register'),
    path('login/', CustomLoginView.as_view(), name='login'),
    path('logout/', LogoutView.as_view(), name='logout'),
    path('post/', PostListAPIView.as_view(), name='post-list'),
    path('post/<int:pk>/', PostDetailAPIView.as_view(), name='post-detail'),
    path('follow/', FollowListAPIView.as_view(), name='follow-list'),
    path('follow/<int:pk>/', FollowDetailAPIView.as_view(), name='follow-detail'),
    path('comment/', CommentListAPIView.as_view(), name='comment-list'),
    path('comment/<int:pk>/', CommentDetailAPIView.as_view(), name='comment-detail'),
]