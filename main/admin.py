from django.contrib import admin
from .models import Assignment, SavedExperiment, Submission

admin.site.register(SavedExperiment)
admin.site.register(Assignment)
admin.site.register(Submission)
