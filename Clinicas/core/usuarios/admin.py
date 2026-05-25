from django.contrib import admin
from django.contrib.auth.admin import UserAdmin
from django.contrib.auth import get_user_model

# Register your models here.
User = get_user_model()

@admin.register(User)
class UsuarioAdmin(UserAdmin):

    list_display=(
        'username',
        'email',
        'tipo',
        'is_active',
    )

    list_filter=(
        'tipo',
        'is_active',
    )

    search_fields = ('username', 'email')

    fieldsets= UserAdmin.fieldsets + (
        (
            'Informações adcionais',
            {
                'fields': ('tipo', 'telefone')
            }
        ),
    )
