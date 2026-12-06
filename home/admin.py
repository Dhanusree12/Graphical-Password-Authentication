from django.contrib import admin
from .models import LoginInfo

admin.site.site_header = "Administrator"
admin.site.site_title = "Admin"
admin.site.index_title = "Site Admin"
admin.site.register(LoginInfo)
