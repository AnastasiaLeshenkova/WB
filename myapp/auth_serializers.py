# from rest_framework import serializers
# from django.contrib.auth import authenticate, get_user_model
# from django.contrib.auth.password_validation import validate_password
# from .models import Employee

# CustomUser = get_user_model()

# class UserSerializer(serializers.ModelSerializer):
#     employee_details = serializers.SerializerMethodField()
    
#     class Meta:
#         model = CustomUser
#         fields = ['id', 'username', 'email', 'first_name', 'last_name', 
#                  'phone', 'employee', 'employee_details', 'is_staff', 'is_active']
#         read_only_fields = ['is_staff', 'is_active']
    
#     def get_employee_details(self, obj):
#         if obj.employee:
#             return {
#                 'id': obj.employee.id,
#                 'full_name': obj.employee.full_name,
#                 'subdivision': str(obj.employee.subdivision) if obj.employee.subdivision else None,
#                 'access_group': str(obj.employee.access_group) if obj.employee.access_group else None
#             }
#         return None

# class RegisterSerializer(serializers.ModelSerializer):
#     password = serializers.CharField(write_only=True, required=True, validators=[validate_password])
#     password2 = serializers.CharField(write_only=True, required=True)
    
#     class Meta:
#         model = CustomUser
#         fields = ['username', 'password', 'password2', 'email', 'phone', 'employee']
    
#     def validate(self, attrs):
#         if attrs['password'] != attrs['password2']:
#             raise serializers.ValidationError({"password": "Пароли не совпадают"})
#         return attrs
    
#     def create(self, validated_data):
#         validated_data.pop('password2')
#         user = CustomUser.objects.create_user(**validated_data)
#         return user

# class LoginSerializer(serializers.Serializer):
#     username = serializers.CharField(required=True)
#     password = serializers.CharField(write_only=True, required=True)
    
#     def validate(self, data):
#         username = data.get('username')
#         password = data.get('password')
        
#         if username and password:
#             user = authenticate(username=username, password=password)
#             if user:
#                 if not user.is_active:
#                     raise serializers.ValidationError("Пользователь неактивен")
#                 data['user'] = user
#             else:
#                 raise serializers.ValidationError("Неверные учетные данные")
#         else:
#             raise serializers.ValidationError("Необходимо указать имя пользователя и пароль")
#         return data