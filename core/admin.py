from django.contrib import admin

from core.models import SliderBanners, SideBanners, MiddleBanners, SiteSettings

admin.site.register(SliderBanners)
admin.site.register(SideBanners)
admin.site.register(MiddleBanners)
admin.site.register(SiteSettings)