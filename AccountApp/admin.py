from django.contrib import admin
from django.contrib.auth.admin import UserAdmin
from AppointmentApp.admin import AppointmentInline

from .models import Doctor, Patient, Specialty, User


# --------------------------------------------------------------
# User : formulaire de création dédié (mot de passe haché)
# --------------------------------------------------------------
@admin.register(User)
class CustomUserAdmin(UserAdmin):
    add_fieldsets = UserAdmin.add_fieldsets + (
        ('Informations personnelles', {
            'fields': ('first_name', 'last_name', 'email'),
        }),
    )


# --------------------------------------------------------------
# Specialty
# --------------------------------------------------------------
@admin.register(Specialty)
class SpecialtyAdmin(admin.ModelAdmin):
    list_display = ('name',)
    search_fields = ('name',)
    ordering = ('name',)



# --------------------------------------------------------------
# Doctor
# --------------------------------------------------------------
@admin.register(Doctor)
class DoctorAdmin(admin.ModelAdmin):
    list_display = ('last_name', 'first_name', 'license_number', 'phone')
    list_filter = ('specialties',)
    search_fields = ('license_number', 'last_name', 'first_name')
    ordering = ('last_name',)
    filter_horizontal = ('specialties',)

    fieldsets = (
        ('Compte', {
            'fields': ('username', 'first_name', 'last_name', 'email'),
        }),
        ('Médecin', {
            'fields': ('license_number', 'phone', 'specialties'),
        }),
    )

    def get_readonly_fields(self, request, obj=None):
        # Le numéro d'inscription ne peut plus être modifié après la création
        return ('license_number',) if obj else ()

    def save_model(self, request, obj, form, change):
        # Pas de mot de passe saisi ici : on le rend inutilisable
        if not obj.password:
            obj.set_unusable_password()
        super().save_model(request, obj, form, change)




# --------------------------------------------------------------
# Patient
# --------------------------------------------------------------
@admin.register(Patient)
class PatientAdmin(admin.ModelAdmin):
    list_display = ('last_name', 'first_name', 'national_id', 'phone', 'birth_date')
    search_fields = ('last_name', 'first_name', 'national_id')
    ordering = ('last_name',)
    inlines = [AppointmentInline]

    fieldsets = (
        ('Compte', {
            'fields': ('username', 'first_name', 'last_name', 'email'),
        }),
        ('Patient', {
            'fields': ('national_id', 'phone', 'birth_date'),
        }),
    )

    def get_readonly_fields(self, request, obj=None):
        # Le CIN ne peut plus être modifié après la création
        return ('national_id',) if obj else ()

    def save_model(self, request, obj, form, change):
        # Pas de mot de passe saisi ici : on le rend inutilisable
        if not obj.password:
            obj.set_unusable_password()
        super().save_model(request, obj, form, change)