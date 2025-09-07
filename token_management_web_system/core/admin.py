from django.contrib import admin
from .models import Organisation, TokenService


class OrganisationAdmin(admin.ModelAdmin):
    list_display = ('org_name', 'admin')
    search_fields = ('org_name', 'admin__username', 'admin__email')
class TokenServiceAdmin(admin.ModelAdmin):
    list_display = ('service_name', 'organisation', 'num_tokens', 'end_time')
    search_fields = ('service_name', 'organisation__org_name')
    list_filter = ('end_time',)
    
# Register your models here.
admin.site.register(Organisation, OrganisationAdmin)
admin.site.register(TokenService, TokenServiceAdmin)
