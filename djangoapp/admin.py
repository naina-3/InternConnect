
from django.contrib import admin
from .models import Users, Company, Internship, Skill, Application, ApplicationSkill

admin.site.register(Users)
admin.site.register(Company)
admin.site.register(Internship)
admin.site.register(Skill)
admin.site.register(Application)
admin.site.register(ApplicationSkill)
