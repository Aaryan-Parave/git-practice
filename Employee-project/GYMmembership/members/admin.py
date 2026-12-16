from django.contrib import admin
from .models import Member, Membership

admin.site.register(Membership)
admin.site.register(Member)
