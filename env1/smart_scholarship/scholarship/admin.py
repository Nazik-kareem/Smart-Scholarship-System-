from django.contrib import admin
from .models import (
    User,
    StudentProfile,
    DonorProfile,
    Scholarship,
    Application,
    application_documents,
    application_status_history,
    donor_funding,
    funding_match,
    notification,
    MLModelRun,
    MLRecommendation,
)


@admin.register(User)
class UserAdmin(admin.ModelAdmin):
    list_display = ('username', 'email', 'first_name', 'last_name', 'roleChoices', 'is_active', 'is_staff')
    list_filter = ('roleChoices', 'is_active', 'is_staff')
    search_fields = ('username', 'email', 'first_name', 'last_name')


@admin.register(StudentProfile)
class StudentProfileAdmin(admin.ModelAdmin):
    list_display = ('user', 'cnic', 'city', 'district', 'institution', 'cgpa', 'monthly_income')
    list_filter = ('city', 'district', 'institution')
    search_fields = ('user__username', 'user__email', 'cnic', 'institution')


@admin.register(DonorProfile)
class DonorProfileAdmin(admin.ModelAdmin):
    list_display = ('user', 'organization_name', 'city', 'district')
    list_filter = ('city', 'district')
    search_fields = ('user__username', 'organization_name', 'city')


@admin.register(Scholarship)
class ScholarshipAdmin(admin.ModelAdmin):
    list_display = ('title', 'donor', 'amount', 'application_deadline', 'status', 'created_by_user')
    list_filter = ('status', 'application_deadline')
    search_fields = ('title', 'donor__organization_name')


@admin.register(Application)
class ApplicationAdmin(admin.ModelAdmin):
    list_display = ('scholarship', 'student', 'status', 'cgpa', 'income', 'application_date')
    list_filter = ('status', 'application_date')
    search_fields = ('scholarship__title', 'student__user__username')


@admin.register(application_documents)
class ApplicationDocumentsAdmin(admin.ModelAdmin):
    list_display = ('application_id', 'document_type', 'verification_status', 'varified_by_id')
    list_filter = ('verification_status', 'document_type')
    search_fields = ('application_id__scholarship__title', 'application_id__student__user__username')


@admin.register(application_status_history)
class ApplicationStatusHistoryAdmin(admin.ModelAdmin):
    list_display = ('application_id', 'previous_status', 'new_status', 'changed_by_id', 'changed_at')
    list_filter = ('new_status', 'changed_at')
    search_fields = ('application_id__scholarship__title',)


@admin.register(donor_funding)
class DonorFundingAdmin(admin.ModelAdmin):
    list_display = ('donor_id', 'scholarship_id', 'total_amount', 'remaing_amount', 'number_of_students', 'funded_at')
    list_filter = ('funded_at', 'preferred_city')
    search_fields = ('donor_id__organization_name', 'scholarship_id__title')


@admin.register(funding_match)
class FundingMatchAdmin(admin.ModelAdmin):
    list_display = ('funding_id', 'application_id', 'allocated_amount', 'selection_method', 'status', 'matched_at')
    list_filter = ('status', 'selection_method', 'matched_at')
    search_fields = ('funding_id__scholarship_id__title', 'application_id__student__user__username')



@admin.register(MLModelRun)
class MLModelRunAdmin(admin.ModelAdmin):
    list_display = ('algorithm', 'model_version', 'training_samples', 'accuracy', 'is_active', 'trained_at')
    list_filter = ('is_active', 'trained_at')
    search_fields = ('algorithm', 'model_version')


@admin.register(MLRecommendation)
class MLRecommendationAdmin(admin.ModelAdmin):
    list_display = ('application', 'funding', 'model_run', 'eligibility_score', 'predicted_eligible', 'rank', 'recommended_at')
    list_filter = ('predicted_eligible', 'rank', 'recommended_at')
    search_fields = ('application__student__user__username', 'funding__scholarship__title')


@admin.register(notification)
class NotificationAdmin(admin.ModelAdmin):
    list_display = ('user_id', 'message_preview', 'is_read', 'created_at')
    list_filter = ('is_read', 'created_at')
    search_fields = ('user_id__username', 'message')

    def message_preview(self, obj):
        return obj.message[:50] + '...' if len(obj.message) > 50 else obj.message
    message_preview.short_description = 'Message'