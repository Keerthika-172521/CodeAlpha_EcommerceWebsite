from django.urls import path
from . import views
from django.conf import settings
from django.conf.urls.static import static

urlpatterns = [
    path('', views.home, name='home'),
    path('signup/', views.signup, name='signup'),

    path('post/create/', views.create_post, name='create_post'),
    path('post/<int:post_id>/delete/', views.delete_post, name='delete_post'),
    path('post/<int:post_id>/comment/', views.add_comment, name='add_comment'),
    path('post/<int:post_id>/like/', views.toggle_like, name='toggle_like'),

    # Edit profile MUST come before the username route
    path('profile/edit/', views.edit_profile, name='edit_profile'),

    path('profile/<str:username>/', views.profile, name='profile'),

    path('follow/<str:username>/', views.toggle_follow, name='toggle_follow'),
    path('explore/', views.explore, name='explore'),
    path('post/<int:post_id>/edit/', views.edit_post, name='edit_post'),
]
if settings.DEBUG:
    urlpatterns += static(
        settings.MEDIA_URL,
        document_root=settings.MEDIA_ROOT
    )