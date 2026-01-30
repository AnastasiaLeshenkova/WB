from rest_framework import serializers
from django.contrib.auth import authenticate, get_user_model
from django.contrib.auth.password_validation import validate_password
from .models import *

CustomUser = get_user_model()


# class UserSerializer(serializers.ModelSerializer):
#     class Meta:
#         model = User
#         fields = ['id', 'username', 'email', 'first_name', 'last_name']

class UserSerializer(serializers.ModelSerializer):
    employee_details = serializers.SerializerMethodField()
    
    class Meta:
        model = CustomUser  # ← ИСПОЛЬЗУЕМ КАСТОМНУЮ МОДЕЛЬ
        fields = ['id', 'username', 'email', 'first_name', 'last_name', 
                 'phone', 'employee', 'employee_details', 'is_staff', 'is_active']
        read_only_fields = ['is_staff', 'is_active']
    
    def get_employee_details(self, obj):
        if obj.employee:
            return {
                'id': obj.employee.id,
                'full_name': obj.employee.full_name,
                'subdivision': str(obj.employee.subdivision) if obj.employee.subdivision else None,
                'access_group': str(obj.employee.access_group) if obj.employee.access_group else None
            }
        return None
    
class RegisterSerializer(serializers.ModelSerializer):
    password = serializers.CharField(write_only=True, required=True, validators=[validate_password])
    password2 = serializers.CharField(write_only=True, required=True)
    
    class Meta:
        model = CustomUser
        fields = ['username', 'password', 'password2', 'email', 'phone', 'employee']
    
    def validate(self, attrs):
        if attrs['password'] != attrs['password2']:
            raise serializers.ValidationError({"password": "Пароли не совпадают"})
        return attrs
    
    def create(self, validated_data):
        validated_data.pop('password2')
        user = CustomUser.objects.create_user(**validated_data)
        return user

class LoginSerializer(serializers.Serializer):
    username = serializers.CharField(required=True)
    password = serializers.CharField(write_only=True, required=True)
    
    def validate(self, data):
        username = data.get('username')
        password = data.get('password')
        
        if username and password:
            user = authenticate(username=username, password=password)
            if user:
                if not user.is_active:
                    raise serializers.ValidationError("Пользователь неактивен")
                data['user'] = user
            else:
                raise serializers.ValidationError("Неверные учетные данные")
        else:
            raise serializers.ValidationError("Необходимо указать имя пользователя и пароль")
        return data

class AccessGroupSerializer(serializers.ModelSerializer):
    class Meta:
        model = AccessGroup
        fields = '__all__'

class ManufacturerSerializer(serializers.ModelSerializer):
    class Meta:
        model = Manufacturer
        fields = '__all__'

class FundingSourceSerializer(serializers.ModelSerializer):
    class Meta:
        model = FundingSource
        fields = '__all__'

class ServiceCompanySerializer(serializers.ModelSerializer):
    class Meta:
        model = ServiceCompany
        fields = '__all__'

class SubdivisionSerializer(serializers.ModelSerializer):
    head_details = serializers.StringRelatedField(source='head', read_only=True)
    
    class Meta:
        model = Subdivision
        fields = '__all__'

class EmployeeSerializer(serializers.ModelSerializer):
    access_group_details = AccessGroupSerializer(source='access_group', read_only=True)
    subdivision_details = SubdivisionSerializer(source='subdivision', read_only=True)
    
    class Meta:
        model = Employee
        fields = '__all__'
        extra_kwargs = {
            'password': {'write_only': True}
        }

class ResearchTypeGroupSerializer(serializers.ModelSerializer):
    class Meta:
        model = ResearchTypeGroup
        fields = '__all__'

class ResearchTypeSerializer(serializers.ModelSerializer):
    group_details = ResearchTypeGroupSerializer(source='group', read_only=True)
    
    class Meta:
        model = ResearchType
        fields = '__all__'

class RoomSerializer(serializers.ModelSerializer):
    responsible_details = EmployeeSerializer(source='responsible', read_only=True)
    
    class Meta:
        model = Room
        fields = '__all__'

class AnalyzerModelSerializer(serializers.ModelSerializer):
    manufacturer_details = ManufacturerSerializer(source='manufacturer', read_only=True)
    research_types_details = ResearchTypeSerializer(source='research_types', many=True, read_only=True)
    
    class Meta:
        model = AnalyzerModel
        fields = '__all__'

class AnalyzerSerializer(serializers.ModelSerializer):
    model_details = AnalyzerModelSerializer(source='model', read_only=True)
    responsible_details = EmployeeSerializer(source='responsible', read_only=True)
    subdivision_details = SubdivisionSerializer(source='subdivision', read_only=True)
    room_details = RoomSerializer(source='room', read_only=True)
    service_company_details = ServiceCompanySerializer(source='service_company', read_only=True)
    
    class Meta:
        model = Analyzer
        fields = '__all__'

class ConsumableVariantSerializer(serializers.ModelSerializer):
    class Meta:
        model = ConsumableVariant
        fields = '__all__'

class ReagentSerializer(serializers.ModelSerializer):
    manufacturer_details = ManufacturerSerializer(source='manufacturer', read_only=True)
    variant_details = ConsumableVariantSerializer(source='variant', read_only=True)
    compatible_analyzers_details = AnalyzerModelSerializer(source='compatible_analyzers', many=True, read_only=True)
    research_types_details = ResearchTypeSerializer(source='research_types', many=True, read_only=True)
    
    class Meta:
        model = Reagent
        fields = '__all__'

class StoragePlaceSerializer(serializers.ModelSerializer):
    room_details = RoomSerializer(source='room', read_only=True)
    responsible_details = EmployeeSerializer(source='responsible', read_only=True)
    
    class Meta:
        model = StoragePlace
        fields = '__all__'

class LotSerializer(serializers.ModelSerializer):
    reagent_details = ReagentSerializer(source='reagent', read_only=True)
    funding_source_details = FundingSourceSerializer(source='funding_source', read_only=True)
    storage_place_details = StoragePlaceSerializer(source='storage_place', read_only=True)
    is_expired = serializers.ReadOnlyField()
    remaining_days = serializers.ReadOnlyField()
    
    class Meta:
        model = Lot
        fields = '__all__'


class ReceiptSerializer(serializers.ModelSerializer):
    reagent_details = ReagentSerializer(source='reagent', read_only=True)
    funding_source_details = FundingSourceSerializer(source='funding_source', read_only=True)
    storage_place_details = StoragePlaceSerializer(source='storage_place', read_only=True)
    employee_details = EmployeeSerializer(source='employee', read_only=True)
    
    class Meta:
        model = Receipt
        fields = '__all__'
        read_only_fields = ['receipt_date']

class LotMovementJournalSerializer(serializers.ModelSerializer):
    lot_details = LotSerializer(source='lot', read_only=True)
    destination_storage_details = StoragePlaceSerializer(source='destination_storage', read_only=True)
    employee_details = EmployeeSerializer(source='employee', read_only=True)
    
    class Meta:
        model = LotMovementJournal
        fields = '__all__'
        read_only_fields = ['date']

class AnalyzerMaintenanceJournalSerializer(serializers.ModelSerializer):
    analyzer_details = AnalyzerSerializer(source='analyzer', read_only=True)
    employee_details = EmployeeSerializer(source='employee', read_only=True)
    
    class Meta:
        model = AnalyzerMaintenanceJournal
        fields = '__all__'
        read_only_fields = ['date']

class ReceiptCreateSerializer(serializers.ModelSerializer):
    class Meta:
        model = Receipt
        fields = '__all__'

class LotMovementJournalCreateSerializer(serializers.ModelSerializer):
    class Meta:
        model = LotMovementJournal
        fields = '__all__'

class AnalyzerMaintenanceJournalCreateSerializer(serializers.ModelSerializer):
    class Meta:
        model = AnalyzerMaintenanceJournal
        fields = '__all__'