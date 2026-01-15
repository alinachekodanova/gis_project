from django.contrib import admin
from .models import Post, Comment


class PostAdmin(admin.ModelAdmin):
    """Конфигурация панели администратора для управления публикациями."""

    list_display = (
        "pk",
        "content",
        "pub_date",
        "author",
        #"group",
        #"likes",
    )
    
    search_fields = ("content",)
    list_filter = ("pub_date",)
    empty_value_display = "-пусто-"

class CommentsAdmin(admin.ModelAdmin):
    """Конфигурация панели администратора для управления комментариями."""

    list_display = ("post", "author", "text")


admin.site.register(Post, PostAdmin)
admin.site.register(Comment, CommentsAdmin)