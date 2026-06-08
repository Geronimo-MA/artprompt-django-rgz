from django.urls import path, register_converter
from . import views
from .converters import FourDigitYearConverter


register_converter(FourDigitYearConverter, "year4")


urlpatterns = [
    path('', views.ArtPromptHome.as_view(), name='home'),

    path('add-plain/', views.add_plain, name='add_plain'),
    path('add-model/', views.CreatePrompt.as_view(), name='add_model'),
    path('upload-file/', views.upload_file, name='upload_file'),

    path('about/', views.AboutView.as_view(), name='about'),
    path('categories/', views.categories, name='categories'),

    path('category/<slug:cat_slug>/', views.ArtPromptCategory.as_view(), name='category'),
    path('tag/<slug:tag_slug>/', views.ArtPromptTag.as_view(), name='tag'),
    path('ideas/<slug:idea_slug>/comment/', views.add_comment, name='add_comment'),
    path('ideas/<slug:idea_slug>/like/', views.like_prompt, name='like_prompt'),
    path('ideas/<slug:idea_slug>/dislike/', views.dislike_prompt, name='dislike_prompt'),
    path('ideas/<slug:idea_slug>/repost/', views.repost_prompt, name='repost_prompt'),
    path('ideas/<int:idea_id>/', views.idea_by_id, name='idea_id'),
    path('ideas/<slug:idea_slug>/edit/', views.UpdatePrompt.as_view(), name='edit_prompt'),
    path('ideas/<slug:idea_slug>/delete/', views.DeletePrompt.as_view(), name='delete_prompt'),
    path('ideas/<slug:idea_slug>/', views.ShowPrompt.as_view(), name='idea_slug'),

    path('archive/<year4:year>/', views.archive, name='archive'),
    path('search/', views.search, name='search'),
    path('generate/', views.generate, name='generate'),
    path('go-home/', views.go_home, name='go_home'),

    path('orm-examples/', views.orm_examples, name='orm_examples'),
]