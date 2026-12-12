from django.contrib import admin
from .models import Members

class MemberAdmin(admin.ModelAdmin):
    list_display = ("firstname", "lastname")


# Register your models here.
admin.site.register(Members, MemberAdmin)