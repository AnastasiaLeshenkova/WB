from django.contrib import admin
from django.contrib.auth.admin import UserAdmin
from django.contrib.auth import get_user_model
from .models import *

CustomUser = get_user_model()

@admin.register(CustomUser)
class CustomUserAdmin(UserAdmin):
    list_display = ('username', 'email', 'phone', 'employee', 'is_staff')
    list_filter = ('is_staff', 'is_superuser', 'is_active')
    fieldsets = UserAdmin.fieldsets + (
        ('Дополнительная информация', {'fields': ('phone', 'employee')}),
    )
    search_fields = ('username', 'email', 'phone')

@admin.register(AccessGroup)
class AccessGroupAdmin(admin.ModelAdmin):
    list_display = ('name',)
    search_fields = ('name', 'note')

@admin.register(Manufacturer)
class ManufacturerAdmin(admin.ModelAdmin):
    list_display = ('name',)
    search_fields = ('name', 'note')

@admin.register(FundingSource)
class FundingSourceAdmin(admin.ModelAdmin):
    list_display = ('name',)
    search_fields = ('name', 'note')

@admin.register(ServiceCompany)
class ServiceCompanyAdmin(admin.ModelAdmin):
    list_display = ('name', 'phone', 'email')
    search_fields = ('name', 'responsible_person', 'address')

@admin.register(Subdivision)
class SubdivisionAdmin(admin.ModelAdmin):
    list_display = ('name', 'head')
    search_fields = ('name', 'note')

@admin.register(Employee)
class EmployeeAdmin(admin.ModelAdmin):
    list_display = ('surname_initials', 'full_name', 'subdivision', 'access_group')
    list_filter = ('subdivision', 'access_group')
    search_fields = ('surname_initials', 'full_name', 'login', 'email')

@admin.register(ResearchTypeGroup)
class ResearchTypeGroupAdmin(admin.ModelAdmin):
    list_display = ('name',)
    search_fields = ('name', 'note')

@admin.register(ResearchType)
class ResearchTypeAdmin(admin.ModelAdmin):
    list_display = ('name', 'group')
    list_filter = ('group',)
    search_fields = ('name', 'note')

@admin.register(Room)
class RoomAdmin(admin.ModelAdmin):
    list_display = ('name', 'responsible')
    search_fields = ('name', 'note')

@admin.register(AnalyzerModel)
class AnalyzerModelAdmin(admin.ModelAdmin):
    list_display = ('name', 'manufacturer', 'maintenance_periodicity')
    list_filter = ('manufacturer',)
    search_fields = ('name', 'note')
    filter_horizontal = ('research_types',)

@admin.register(Analyzer)
class AnalyzerAdmin(admin.ModelAdmin):
    list_display = ('name', 'model', 'serial_number', 'status', 'subdivision', 'room')
    list_filter = ('status', 'model', 'subdivision', 'maintenance_type')
    search_fields = ('name', 'serial_number', 'inventory_number', 'note')
    #readonly_fields = ('created_at', 'updated_at')

@admin.register(ConsumableVariant)
class ConsumableVariantAdmin(admin.ModelAdmin):
    list_display = ('name',)
    search_fields = ('name', 'note')

@admin.register(Reagent)
class ReagentAdmin(admin.ModelAdmin):
    list_display = ('name', 'manufacturer', 'type', 'temperature_regime', 'release_form')
    list_filter = ('type', 'temperature_regime', 'manufacturer')
    search_fields = ('name', 'note')
    filter_horizontal = ('compatible_analyzers', 'research_types')

@admin.register(StoragePlace)
class StoragePlaceAdmin(admin.ModelAdmin):
    list_display = ('name', 'room', 'type', 'temperature_regime', 'capacity', 'responsible')
    list_filter = ('type', 'room')
    search_fields = ('name', 'note')
    readonly_fields = ('created_at', 'updated_at')

@admin.register(Lot)
class LotAdmin(admin.ModelAdmin):
    list_display = ('reagent', 'batch_number', 'expiry_date', 'quantity', 'storage_place', 'is_expired')
    list_filter = ('reagent', 'storage_place', 'quality_doubt_flag')
    search_fields = ('batch_number', 'note')

    readonly_fields = ('created_at', 'updated_at')
    
    def is_expired(self, obj):
        return obj.is_expired
    is_expired.boolean = True
    is_expired.short_description = 'Просрочен'

    def remaining_days(self, obj):
        return obj.remaining_days
    remaining_days.short_description = 'Осталось дней'

@admin.register(Receipt)
class ReceiptAdmin(admin.ModelAdmin):
    list_display = ('reagent', 'batch_number', 'units_in_box', 'receipt_date', 'employee')
    list_filter = ('reagent', 'funding_source')
    search_fields = ('batch_number', 'note')
    readonly_fields = ('receipt_date',)

@admin.register(LotMovementJournal)
class LotMovementJournalAdmin(admin.ModelAdmin):
    list_display = ('lot', 'operation', 'quantity', 'date', 'employee')
    list_filter = ('operation', 'date')
    search_fields = ('lot__reagent__name', 'note')
    readonly_fields = ('date',)

@admin.register(AnalyzerMaintenanceJournal)
class AnalyzerMaintenanceJournalAdmin(admin.ModelAdmin):
    list_display = ('analyzer', 'employee', 'date', 'status', 'performed_by', 'planned')
    list_filter = ('status', 'performed_by', 'planned', 'date')
    search_fields = ('analyzer__name', 'action_description', 'note')
    readonly_fields = ('date',)