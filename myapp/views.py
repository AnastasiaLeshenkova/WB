from django.shortcuts import render
from rest_framework import viewsets, filters, status
from rest_framework.decorators import action, api_view, permission_classes
from rest_framework.response import Response
from rest_framework.permissions import AllowAny, IsAuthenticated
from rest_framework.authtoken.models import Token
from django_filters.rest_framework import DjangoFilterBackend
from django.utils import timezone
from datetime import timedelta
from django.contrib.auth import login, logout
from django.db.models import Sum, Count
from .models import *
from .serializers import *
from django.contrib.auth import get_user_model

CustomUser = get_user_model()

def home(request):
    return render(request, 'index.html')

class AccessGroupViewSet(viewsets.ModelViewSet):
    queryset = AccessGroup.objects.all()
    serializer_class = AccessGroupSerializer
    permission_classes = [IsAuthenticated]
    filter_backends = [DjangoFilterBackend, filters.SearchFilter, filters.OrderingFilter]
    search_fields = ['name', 'note']
    filterset_fields = ['name']
    ordering_fields = ['name']

class ManufacturerViewSet(viewsets.ModelViewSet):
    queryset = Manufacturer.objects.all()
    serializer_class = ManufacturerSerializer
    permission_classes = [IsAuthenticated]
    filter_backends = [DjangoFilterBackend, filters.SearchFilter, filters.OrderingFilter]
    search_fields = ['name', 'note']
    filterset_fields = ['name']
    ordering_fields = ['name']

class FundingSourceViewSet(viewsets.ModelViewSet):
    queryset = FundingSource.objects.all()
    serializer_class = FundingSourceSerializer
    permission_classes = [IsAuthenticated]
    filter_backends = [DjangoFilterBackend, filters.SearchFilter, filters.OrderingFilter]
    search_fields = ['name', 'note']
    filterset_fields = ['name']
    ordering_fields = ['name']

class ServiceCompanyViewSet(viewsets.ModelViewSet):
    queryset = ServiceCompany.objects.all()
    serializer_class = ServiceCompanySerializer
    permission_classes = [IsAuthenticated]
    filter_backends = [DjangoFilterBackend, filters.SearchFilter, filters.OrderingFilter]
    search_fields = ['name', 'address', 'responsible_person', 'phone', 'email']
    filterset_fields = ['name']
    ordering_fields = ['name']

class SubdivisionViewSet(viewsets.ModelViewSet):
    queryset = Subdivision.objects.all()
    serializer_class = SubdivisionSerializer
    permission_classes = [IsAuthenticated]
    filter_backends = [DjangoFilterBackend, filters.SearchFilter, filters.OrderingFilter]
    search_fields = ['name', 'note']
    filterset_fields = ['name']
    ordering_fields = ['name']
    
    @action(detail=True, methods=['get'])
    def employees(self, request, pk=None):
        subdivision = self.get_object()
        employees = subdivision.employees.all()
        serializer = EmployeeSerializer(employees, many=True)
        return Response(serializer.data)

class EmployeeViewSet(viewsets.ModelViewSet):
    queryset = Employee.objects.all()
    serializer_class = EmployeeSerializer
    permission_classes = [IsAuthenticated]
    filter_backends = [DjangoFilterBackend, filters.SearchFilter, filters.OrderingFilter]
    search_fields = ['surname_initials', 'full_name', 'login', 'email', 'note']
    filterset_fields = ['subdivision', 'access_group']
    ordering_fields = ['surname_initials', 'full_name', 'created_at']

class ResearchTypeGroupViewSet(viewsets.ModelViewSet):
    queryset = ResearchTypeGroup.objects.all()
    serializer_class = ResearchTypeGroupSerializer
    permission_classes = [IsAuthenticated]
    filter_backends = [DjangoFilterBackend, filters.SearchFilter, filters.OrderingFilter]
    search_fields = ['name', 'note']
    filterset_fields = ['name']
    ordering_fields = ['name']

class ResearchTypeViewSet(viewsets.ModelViewSet):
    queryset = ResearchType.objects.all()
    serializer_class = ResearchTypeSerializer
    permission_classes = [IsAuthenticated]
    filter_backends = [DjangoFilterBackend, filters.SearchFilter, filters.OrderingFilter]
    search_fields = ['name', 'note']
    filterset_fields = ['group', 'name']
    ordering_fields = ['name', 'group__name']

class RoomViewSet(viewsets.ModelViewSet):
    queryset = Room.objects.all()
    serializer_class = RoomSerializer
    permission_classes = [IsAuthenticated]
    filter_backends = [DjangoFilterBackend, filters.SearchFilter, filters.OrderingFilter]
    search_fields = ['name', 'note']
    filterset_fields = ['responsible']
    ordering_fields = ['name']

class AnalyzerModelViewSet(viewsets.ModelViewSet):
    queryset = AnalyzerModel.objects.all()
    serializer_class = AnalyzerModelSerializer
    permission_classes = [IsAuthenticated]
    filter_backends = [DjangoFilterBackend, filters.SearchFilter, filters.OrderingFilter]
    search_fields = ['name', 'note']
    filterset_fields = ['manufacturer']
    ordering_fields = ['name']

class AnalyzerViewSet(viewsets.ModelViewSet):
    queryset = Analyzer.objects.all()
    serializer_class = AnalyzerSerializer
    permission_classes = [IsAuthenticated]
    filter_backends = [DjangoFilterBackend, filters.SearchFilter, filters.OrderingFilter]
    search_fields = ['name', 'serial_number', 'inventory_number', 'note']
    filterset_fields = ['model', 'status', 'subdivision', 'room', 'maintenance_type']
    ordering_fields = ['name', 'serial_number', 'last_maintenance_date']
    
    @action(detail=True, methods=['get'])
    def maintenance_history(self, request, pk=None):
        analyzer = self.get_object()
        maintenance_records = analyzer.maintenance_records.all()
        serializer = AnalyzerMaintenanceJournalSerializer(maintenance_records, many=True)
        return Response(serializer.data)

class ConsumableVariantViewSet(viewsets.ModelViewSet):
    queryset = ConsumableVariant.objects.all()
    serializer_class = ConsumableVariantSerializer
    permission_classes = [IsAuthenticated]
    filter_backends = [DjangoFilterBackend, filters.SearchFilter, filters.OrderingFilter]
    search_fields = ['name', 'note']
    filterset_fields = ['name']
    ordering_fields = ['name']

class ReagentViewSet(viewsets.ModelViewSet):
    queryset = Reagent.objects.all()
    serializer_class = ReagentSerializer
    permission_classes = [IsAuthenticated]
    filter_backends = [DjangoFilterBackend, filters.SearchFilter, filters.OrderingFilter]
    search_fields = ['name', 'note']
    filterset_fields = ['type', 'temperature_regime', 'manufacturer', 'variant', 'release_form']
    ordering_fields = ['name']
    
    @action(detail=True, methods=['get'])
    def compatible_analyzers_list(self, request, pk=None):
        reagent = self.get_object()
        analyzers = reagent.compatible_analyzers.all()
        serializer = AnalyzerModelSerializer(analyzers, many=True)
        return Response(serializer.data)
    
    @action(detail=True, methods=['get'])
    def lots(self, request, pk=None):
        reagent = self.get_object()
        lots = reagent.lots.all()
        serializer = LotSerializer(lots, many=True)
        return Response(serializer.data)

class StoragePlaceViewSet(viewsets.ModelViewSet):
    queryset = StoragePlace.objects.all()
    serializer_class = StoragePlaceSerializer
    permission_classes = [IsAuthenticated]
    filter_backends = [DjangoFilterBackend, filters.SearchFilter, filters.OrderingFilter]
    search_fields = ['name', 'note', 'temperature_regime']
    filterset_fields = ['type', 'room', 'responsible']
    ordering_fields = ['name', 'type', 'capacity']
    
    @action(detail=True, methods=['get'])
    def current_lots(self, request, pk=None):
        storage_place = self.get_object()
        lots = storage_place.lots.all()
        serializer = LotSerializer(lots, many=True)
        return Response(serializer.data)

class LotViewSet(viewsets.ModelViewSet):
    queryset = Lot.objects.all()
    serializer_class = LotSerializer
    permission_classes = [IsAuthenticated]
    filter_backends = [DjangoFilterBackend, filters.SearchFilter, filters.OrderingFilter]
    search_fields = ['batch_number', 'note']
    filterset_fields = ['reagent', 'storage_place', 'funding_source', 'quality_doubt_flag']
    ordering_fields = ['expiry_date', 'created_at', 'quantity']
    
    @action(detail=False, methods=['get'])
    def expired(self, request):
        expired_lots = Lot.objects.filter(expiry_date__lt=timezone.now().date())
        serializer = self.get_serializer(expired_lots, many=True)
        return Response(serializer.data)
    
    @action(detail=False, methods=['get'])
    def expiring_soon(self, request):
        # Лоты, срок годности которых истекает в течение 30 дней
        soon_date = timezone.now().date() + timedelta(days=30)
        expiring_lots = Lot.objects.filter(
            expiry_date__gte=timezone.now().date(),
            expiry_date__lte=soon_date
        )
        serializer = self.get_serializer(expiring_lots, many=True)
        return Response(serializer.data)
    
    @action(detail=True, methods=['get'])
    def movement_history(self, request, pk=None):
        lot = self.get_object()
        movements = lot.movements.all()
        serializer = LotMovementJournalSerializer(movements, many=True)
        return Response(serializer.data)

class ReceiptViewSet(viewsets.ModelViewSet):
    queryset = Receipt.objects.all()
    serializer_class = ReceiptSerializer
    permission_classes = [IsAuthenticated]
    filter_backends = [DjangoFilterBackend, filters.SearchFilter, filters.OrderingFilter]
    search_fields = ['batch_number', 'note']
    filterset_fields = ['reagent', 'funding_source', 'storage_place', 'employee']
    ordering_fields = ['receipt_date', 'expiry_date']
    
    def get_serializer_class(self):
        if self.action in ['create', 'update', 'partial_update']:
            return ReceiptCreateSerializer
        return ReceiptSerializer

class LotMovementJournalViewSet(viewsets.ModelViewSet):
    queryset = LotMovementJournal.objects.all()
    serializer_class = LotMovementJournalSerializer
    permission_classes = [IsAuthenticated]
    filter_backends = [DjangoFilterBackend, filters.SearchFilter, filters.OrderingFilter]
    search_fields = ['lot__reagent__name', 'note', 'document_number']
    filterset_fields = ['operation', 'employee', 'write_off_reason']
    ordering_fields = ['date', 'quantity']
    
    def get_serializer_class(self):
        if self.action in ['create', 'update', 'partial_update']:
            return LotMovementJournalCreateSerializer
        return LotMovementJournalSerializer

class AnalyzerMaintenanceJournalViewSet(viewsets.ModelViewSet):
    queryset = AnalyzerMaintenanceJournal.objects.all()
    serializer_class = AnalyzerMaintenanceJournalSerializer
    permission_classes = [IsAuthenticated]
    filter_backends = [DjangoFilterBackend, filters.SearchFilter, filters.OrderingFilter]
    search_fields = ['analyzer__name', 'action_description', 'note']
    filterset_fields = ['analyzer', 'employee', 'status', 'performed_by', 'planned']
    ordering_fields = ['date']
    
    def get_serializer_class(self):
        if self.action in ['create', 'update', 'partial_update']:
            return AnalyzerMaintenanceJournalCreateSerializer
        return AnalyzerMaintenanceJournalSerializer

@api_view(['POST'])
@permission_classes([AllowAny])
def register_view(request):
    serializer = RegisterSerializer(data=request.data)
    if serializer.is_valid():
        user = serializer.save()
        token, created = Token.objects.get_or_create(user=user)
        return Response({
            'user': UserSerializer(user).data,
            'token': token.key,
            'message': 'Регистрация успешна'
        }, status=status.HTTP_201_CREATED)
    return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

@api_view(['POST'])
@permission_classes([AllowAny])
def login_view(request):
    serializer = LoginSerializer(data=request.data)
    if serializer.is_valid():
        user = serializer.validated_data['user']
        login(request, user)
        token, created = Token.objects.get_or_create(user=user)
        return Response({
            'user': UserSerializer(user).data,
            'token': token.key,
            'message': 'Вход выполнен успешно'
        })
    return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

@api_view(['POST'])
@permission_classes([IsAuthenticated])
def logout_view(request):
    try:
        request.user.auth_token.delete()
    except:
        pass
    logout(request)
    return Response({'message': 'Выход выполнен успешно'})

@api_view(['GET'])
@permission_classes([IsAuthenticated])
def current_user_view(request):
    serializer = UserSerializer(request.user)
    return Response(serializer.data)