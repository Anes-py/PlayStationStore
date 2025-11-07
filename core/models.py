from django.db import models



class BaseBanners(models.Model):
    image = models.ImageField(upload_to='images/')
    link = models.URLField()

    def __str__(self):
        return self.link

class SliderBanners(BaseBanners):
    pass


class SideBanners(BaseBanners):
    pass


class MiddleBanners(BaseBanners):
    pass


class SiteSettings(models.Model):
    site_name = models.CharField("site name", max_length=155)
    footer_text = models.CharField("footer text", max_length=155, blank=True)
    footer_contact_phone = models.CharField("footer contact phone", max_length=55, blank=True)
    footer_contact_text = models.CharField("footer contact text", max_length=155, blank=True)
    footer_github_link = models.URLField("footer github link", max_length=100, blank=True)
    footer_telegram_link = models.URLField("footer telegram link", max_length=100, blank=True)
    footer_linkedin_link = models.URLField("footer linkedin link", max_length=100, blank=True)
    footer_instagram_link = models.URLField("footer instagram link", max_length=100, blank=True)

    def __str__(self):
        return self.site_name