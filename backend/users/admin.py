from django.contrib import admin
from django.contrib.auth.admin import UserAdmin
from .models import CustomUser

# Register your models here.
@admin.register(CustomUser)
class CustomUserAdmin(UserAdmin):
    #Formulaire d'édition
    fieldsets = UserAdmin.fieldsets + (
        ('Information supplémentaires', {'fields':('phone','address')}),
    )

    #Formulaire d'ajout
    add_fieldsets = UserAdmin.add_fieldsets + ( 
        ('Information supplémentaires', {'fields': ('email','phone','address')})
    )