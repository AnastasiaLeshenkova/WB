from django.urls import path, include
from rest_framework.routers import DefaultRouter
from . import views
#from myapp.views import home, register_view, login_view, logout_view, current_user_view

router = DefaultRouter()
router.register(r'access-groups', views.AccessGroupViewSet)
router.register(r'manufacturers', views.ManufacturerViewSet)
router.register(r'funding-sources', views.FundingSourceViewSet)
router.register(r'service-companies', views.ServiceCompanyViewSet)
router.register(r'subdivisions', views.SubdivisionViewSet)
router.register(r'employees', views.EmployeeViewSet)
router.register(r'research-type-groups', views.ResearchTypeGroupViewSet)
router.register(r'research-types', views.ResearchTypeViewSet)
router.register(r'rooms', views.RoomViewSet)
router.register(r'analyzer-models', views.AnalyzerModelViewSet)
router.register(r'analyzers', views.AnalyzerViewSet)
router.register(r'consumable-variants', views.ConsumableVariantViewSet)
router.register(r'reagents', views.ReagentViewSet)
router.register(r'storage-places', views.StoragePlaceViewSet)
router.register(r'lots', views.LotViewSet)
router.register(r'receipts', views.ReceiptViewSet)
router.register(r'lot-movements', views.LotMovementJournalViewSet)
router.register(r'maintenance-journal', views.AnalyzerMaintenanceJournalViewSet)

urlpatterns = [
    # Главная страница
    path('', views.home, name='home'),
    path('api/register/', views.register_view, name='register'),
    path('api/login/', views.login_view, name='login'),
    path('api/logout/', views.logout_view, name='logout'),
    path('api/current-user/', views.current_user_view, name='current-user'),
    path('api/', include(router.urls)),
    path('api-auth/', include('rest_framework.urls', namespace='rest_framework')),
]