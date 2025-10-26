from django.conf import settings
from django.conf.urls.static import static
from django.urls import path
from  .import views

urlpatterns = [
    path("post/",views.post_view,name="post_view"),
    path("comment/<int:id>",views.comment_show,name="comment_post"),
    path("show/",views.post_show,name="post_show"),
    path("update/<int:id>",views.update_post,name="update_post"),
    path("delete/<int:id>",views.delete_post,name="delete_post"),
    # path('blog/<int:id>/comments/', views.comment_show, name='comment_show'),
]

if settings.DEBUG:
    urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)
