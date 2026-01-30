from django.db import models
#from django.contrib.auth.models import User
from django.utils import timezone
#from django.core.exceptions import ValidationError
from django.contrib.auth.models import AbstractUser

class CustomUser(AbstractUser):
    """ Пользователь """
    phone = models.CharField(max_length=20, blank=True, verbose_name='Телефон')
    employee = models.OneToOneField(
        'Employee', 
        on_delete=models.SET_NULL, 
        null=True, 
        blank=True,
        related_name='user_account',
        verbose_name='Профиль сотрудника'
    )
    
    class Meta:
        verbose_name = 'Пользователь'
        verbose_name_plural = 'Пользователи'
        ordering = ['username']
    
    def __str__(self):
        return f"{self.username} ({self.email})"

class AccessGroup(models.Model):
    """ Доступ """
    name = models.CharField(
        max_length=255,
        unique=True,
        verbose_name='Наименование'
    )
    note = models.TextField(
        blank=True,
        null=True,
        verbose_name='Примечание'
    )
    
    class Meta:
        verbose_name = 'Группа доступа'
        verbose_name_plural = 'Группы доступа'
        ordering = ['name']
    
    def __str__(self):
        return self.name

class Manufacturer(models.Model):
    """ Производитель """
    name = models.CharField(
        max_length=255,
        unique=True,
        verbose_name='Наименование'
    )
    note = models.TextField(
        blank=True,
        null=True,
        verbose_name='Примечание'
    )

    class Meta:
        verbose_name = 'Производитель'
        verbose_name_plural = 'Производители'
        ordering = ['name']
    
    def __str__(self):
        return self.name

class FundingSource(models.Model):
    """ Финансирование """
    name = models.CharField(
        max_length=255,
        unique=True,
        verbose_name='Название'
    )
    note = models.TextField(
        blank=True,
        null=True,
        verbose_name='Примечание'
    )

    class Meta:
        verbose_name = 'Источник финансирования'
        verbose_name_plural = 'Источники финансирования'
        ordering = ['name']
    
    def __str__(self):
        return self.name

class ServiceCompany(models.Model):
    """ Обслуживающая организация """
    name = models.CharField(
        max_length=255,
        verbose_name='Название'
    )
    address = models.TextField(
        verbose_name='Адрес'
    )
    phone = models.CharField(
        max_length=50,
        verbose_name='Телефон'
    )
    email = models.EmailField(
        verbose_name='E-mail'
    )
    responsible_person = models.CharField(
        max_length=200,
        verbose_name='ФИО ответственного'
    )
    note = models.TextField(
        blank=True,
        null=True,
        verbose_name='Примечание'
    )

    class Meta:
        verbose_name = 'Обслуживающая организация'
        verbose_name_plural = 'Обслуживающие организации'
        ordering = ['name']
    
    def __str__(self):
        return self.name

# Сотрудники подразделение
class Subdivision(models.Model):
    """ Подразделение """
    name = models.CharField(
        max_length=255,
        unique=True,
        verbose_name='Наименование подразделения'
    )
    note = models.TextField(
        blank=True,
        null=True,
        verbose_name='Примечание'
    )

    head = models.ForeignKey(
        'Employee',
        on_delete=models.SET_NULL,
        null=True,
        blank=True,
        related_name='headed_subdivisions',
        verbose_name='Руководитель'
    )
    
    class Meta:
        verbose_name = 'Подразделение'
        verbose_name_plural = 'Подразделения'
        ordering = ['name']
    
    def __str__(self):
        return self.name

class Employee(models.Model):
    """ Сотрудники """
    surname_initials = models.CharField(
        max_length=100,
        verbose_name='Фамилия и инициалы'
    )
    full_name = models.CharField(
        max_length=200,
        verbose_name='Полное ФИО'
    )
    # Связь с группой доступа(ForeignKey на AccessGroup)
    access_group = models.ForeignKey(
        'AccessGroup',
        on_delete=models.SET_NULL,
        null=True,
        related_name='employees',
        verbose_name='Группа доступа'
    )
    # Связь с подразделением(ForeignKey на Subdivision)
    subdivision = models.ForeignKey(
        Subdivision,
        on_delete=models.SET_NULL,
        null=True,
        related_name='employees',
        verbose_name='Подразделение'
    )
    login = models.CharField(
        max_length=150,
        unique=True,
        verbose_name='Логин'
    )
    email = models.EmailField(
        unique=True,
        verbose_name='Email'
    )
    note = models.TextField(
        blank=True,
        null=True,
        verbose_name='Примечание'
    )
    created_at = models.DateTimeField(
        auto_now_add=True,
        verbose_name='Дата создания'
    )
    updated_at = models.DateTimeField(
        auto_now=True,
        verbose_name='Дата обновления'
    )
    class Meta:
        verbose_name = 'Сотрудник'
        verbose_name_plural = 'Сотрудники'
        ordering = ['surname_initials']
    
    def __str__(self):
        return self.full_name



# Исследования
class ResearchTypeGroup(models.Model):
    """ Группы исследования"""
    name = models.CharField(
        max_length=255,
        unique=True,
        verbose_name='Наименование'
    )
    note = models.TextField(
        blank=True,
        null=True,
        verbose_name='Примечание'
    )

    class Meta:
        verbose_name = 'Группа видов исследования'
        verbose_name_plural = 'Группы видов исследования'
        ordering = ['name']
    
    def __str__(self):
        return self.name

class ResearchType(models.Model):
    """ Вид исследования """
    name = models.CharField(
        max_length=255,
        unique=True,
        verbose_name='Наименование'
    )
    note = models.TextField(
        blank=True,
        null=True,
        verbose_name='Примечание'
    )
    # связь с группой исследований 
    group = models.ForeignKey(
        ResearchTypeGroup,
        on_delete=models.CASCADE,
        related_name='research_types',
        verbose_name='Группа'
    )
    
    class Meta:
        verbose_name = 'Вид исследования'
        verbose_name_plural = 'Виды исследований'
        ordering = ['name']
    
    def __str__(self):
        return self.name
#Помещение
class Room(models.Model):
    """ Модель помещения """
    name = models.CharField(
        max_length=255,
        unique=True,
        verbose_name='Наименование'
    )
    note = models.TextField(
        blank=True,
        null=True,
        verbose_name='Примечание'
    )
    responsible = models.ForeignKey(
        'Employee',
        on_delete=models.SET_NULL,
        null=True,
        related_name='rooms',
        verbose_name='Ответственный'
    )
    
    class Meta:
        verbose_name = 'Помещение'
        verbose_name_plural = 'Помещения'
        ordering = ['name']
    
    def __str__(self):
        return self.name

#Анализаторы 
class AnalyzerModel(models.Model):
    """ Анализатор"""
    name = models.CharField(
        max_length=255,
        unique=True,
        verbose_name='Наименование'
    )
    note = models.TextField(
        blank=True,
        null=True,
        verbose_name='Примечание'
    )
    # связь с производителем 
    manufacturer = models.ForeignKey(
        Manufacturer,
        on_delete=models.SET_NULL,
        null=True,
        related_name='analyzer_models',
        verbose_name='Производитель'
    )
    maintenance_periodicity = models.PositiveIntegerField(
        default=30,
        verbose_name='Периодичность обслуживания (дней)'
    )
    research_types = models.ManyToManyField(
        ResearchType,
        related_name='analyzer_models',
        verbose_name='Виды исследований',
        blank=True
    )

    class Meta:
        verbose_name = 'Модель анализатора'
        verbose_name_plural = 'Модели анализаторов'
        ordering = ['name']
    
    def __str__(self):
        return self.name

class Analyzer(models.Model):
    """ Анализатор """
    STATUS_CHOICES = [

        ('active', 'Активный'),
        ('inactive', 'Неактивный'),
        ('in_maintenance', 'На обслуживании'),
        ('broken', 'Неисправен'),

    ]

    MAINTENANCE_TYPE_CHOICES = [

        ('self', 'Сами'),
        ('owner', 'Собственник'),
        ('service', 'Сервисная компания'),

    ]
    
    OWNERSHIP_CHOICES = [

        ('own', 'Собственность'),
        ('rent', 'Аренда'),
        ('free_use', 'Безвозмездное пользование'),

    ]
    
    name = models.CharField(
        max_length=255,
        verbose_name='Наименование'
    )
    note = models.TextField(
        blank=True,
        null=True,
        verbose_name='Примечание'
    )
    # связь с моделью анализатора 
    model = models.ForeignKey(
        'AnalyzerModel',
        on_delete=models.CASCADE,
        related_name='analyzers',
        verbose_name='Модель'
    )
    serial_number = models.CharField(
        max_length=100,
        unique=True,
        verbose_name='Заводской номер'
    )
    inventory_number = models.CharField(
        max_length=100,
        unique=True,
        verbose_name='Инвентарный номер'
    )
    status = models.CharField(
        max_length=20,
        choices=STATUS_CHOICES,
        default='active',
        verbose_name='Состояние'
    )
    ownership_basis = models.CharField(
        max_length=20,
        choices=OWNERSHIP_CHOICES,
        verbose_name='Основание использования'
    )
    usage_term = models.PositiveIntegerField(
        null=True,
        blank=True,
        verbose_name='Срок использования (дней)'
    )
    last_maintenance_date = models.DateField(
        null=True,
        blank=True,
        verbose_name='Дата последнего обслуживания'
    )
    # связь с ответственным
    responsible = models.ForeignKey(
        'Employee',
        on_delete=models.SET_NULL,
        null=True,
        related_name='analyzers_responsible',
        verbose_name='Ответственный'
    )
    # к какому подразделению относится 
    subdivision = models.ForeignKey(
        'Subdivision',
        on_delete=models.SET_NULL,
        null=True,
        related_name='analyzers',
        verbose_name='Подразделение'
    )
    # где размещен 
    room = models.ForeignKey(
        Room,
        on_delete=models.SET_NULL,
        null=True,
        related_name='analyzers',
        verbose_name='Помещение'
    )

    maintenance_type = models.CharField(
        max_length=20,
        choices=MAINTENANCE_TYPE_CHOICES,
        default='self',
        verbose_name='Обслуживание'
    )
    service_company = models.ForeignKey(
        ServiceCompany,
        on_delete=models.SET_NULL,
        null=True,
        blank=True,
        related_name='analyzers',
        verbose_name='Обслуживающая организация'
    )

    class Meta:
        verbose_name = 'Анализатор'
        verbose_name_plural = 'Анализаторы'
        ordering = ['name']
    
    def __str__(self):
        return f"{self.name} ({self.serial_number})"
    
    # def clean(self):
    #     """Валидация: если обслуживание сервисной компанией, должна быть указана компания"""
    #     if self.maintenance_type == 'service' and not self.service_company:
    #         raise ValidationError(
    #             {'service_company': 'При обслуживании сервисной компанией должна быть указана обслуживающая организация.'}
    #         )


# Расходники
class ConsumableVariant(models.Model):
    """Вариант расходного материала"""
    name = models.CharField(
        max_length=255,
        unique=True,
        verbose_name='Название'
    )
    note = models.TextField(
        blank=True,
        null=True,
        verbose_name='Примечание'
    )

    class Meta:
        verbose_name = 'Вариант расходного материала'
        verbose_name_plural = 'Варианты расходных материалов'
        ordering = ['name']
    
    def __str__(self):
        return self.name
    
class Reagent(models.Model):
    """ Реагент """

    TYPE_CHOICES = [

        ('reagent', 'Реагент'),
        ('consumable', 'Расходный материал'),

    ]

    RELEASE_FORM_CHOICES = [

        ('cartridge', 'Картриджи'),
        ('vial', 'Флаконы'),
        ('strip', 'Стрипы'),
        ('bottle', 'Бутылки'),
        ('ampoule', 'Ампулы'),

    ]

    TEMPERATURE_CHOICES = [

        ('cold', 'Холод'),
        ('room', 'Комнатная температура'),
        ('special', 'Специальный режим'),

    ]
    
    name = models.CharField(
        max_length=255,
        unique=True,
        verbose_name='Наименование'
    )
    note = models.TextField(
        blank=True,
        null=True,
        verbose_name='Примечание'
    )
    # связь с производителем 
    manufacturer = models.ForeignKey(
        Manufacturer,
        on_delete=models.SET_NULL,
        null=True,
        related_name='reagents',
        verbose_name='Производитель'
    )
    temperature_regime = models.CharField(
        max_length=50,
        choices=TEMPERATURE_CHOICES,
        default='room',
        verbose_name='Температурный режим'
    )
    type = models.CharField(
        max_length=20,
        choices=TYPE_CHOICES,
        default='reagent',
        verbose_name='Тип'
    )
    variant = models.ForeignKey(
        ConsumableVariant,
        on_delete=models.SET_NULL,
        null=True,
        blank=True,
        related_name='reagents',
        verbose_name='Вариант'
    )
    release_form = models.CharField(
        max_length=20,
        choices=RELEASE_FORM_CHOICES,
        verbose_name='Форма выпуска'
    )
    units_per_box = models.PositiveIntegerField(
        default=1,
        verbose_name='Количество единиц в коробке (типовое)'
    )
    tests_per_unit = models.PositiveIntegerField(
        null=True,
        blank=True,
        verbose_name='Количество исследований на единицу'
    )
    volume = models.DecimalField(
        max_digits=10,
        decimal_places=2,
        null=True,
        blank=True,
        verbose_name='Объем/количество'
    )
    compatible_analyzers = models.ManyToManyField(
        AnalyzerModel,
        related_name='compatible_reagents',
        verbose_name='Совместимые модели анализаторов',
        blank=True
    )
    research_types = models.ManyToManyField(
        ResearchType,
        related_name='reagents',
        verbose_name='Виды исследований',
        blank=True
    )
    class Meta:
        verbose_name = 'Реактив'
        verbose_name_plural = 'Реактивы'
        ordering = ['name']
        
    def __str__(self):
        return self.name



class StoragePlace(models.Model):
    """ Место хранения """

    STORAGE_TYPE_CHOICES = [

        ('refrigerator', 'Холодильник'),
        ('cabinet', 'Шкаф'),
        ('freezer', 'Морозильник'),
        ('shelf', 'Полка'),

    ]
    name = models.CharField(
        max_length=255,
        verbose_name='Наименование'
    )
    note = models.TextField(
        blank=True,
        null=True,
        verbose_name='Примечание'
    )
    room = models.ForeignKey(
        Room,
        on_delete=models.SET_NULL,
        null=True,
        related_name='storage_places',
        verbose_name='Помещение'
    )
    temperature_regime = models.CharField(
        max_length=50,
        verbose_name='Температурный режим'
    )
    capacity = models.PositiveIntegerField(
        verbose_name='Вместимость',
        help_text='Вместимость в единицах'
    )
    type = models.CharField(
        max_length=20,
        choices=STORAGE_TYPE_CHOICES,
        verbose_name='Тип'
    )
    responsible = models.ForeignKey(
        'Employee',
        on_delete=models.SET_NULL,
        null=True,
        related_name='storage_places',
        verbose_name='Ответственный'
    )
    
    created_at = models.DateTimeField(
        auto_now_add=True,
        verbose_name='Дата создания'
    )
    updated_at = models.DateTimeField(
        auto_now=True,
        verbose_name='Дата обновления'
    )
    
    class Meta:
        verbose_name = 'Место хранения'
        verbose_name_plural = 'Места хранения'
        ordering = ['name']
    
    def __str__(self):
         return f"{self.name} ({self.get_type_display()})"

# Лот
class Lot(models.Model):
    """ Лот """

    reagent = models.ForeignKey(
        Reagent,
        on_delete=models.CASCADE,
        related_name='lots',
        verbose_name='Реактив'
    )
    batch_number = models.CharField(
        max_length=100,
        verbose_name='Номер серии'
    )
    expiry_date = models.DateField(
        verbose_name='Срок годности'
    )
    funding_source = models.ForeignKey(
        FundingSource,
        on_delete=models.SET_NULL,
        null=True,
        related_name='lots',
        verbose_name='Источник финансирования'
    )
    quantity = models.PositiveIntegerField(
        verbose_name='Количество в коробке'
    )
    opening_date = models.DateField(
        null=True,
        blank=True,
        verbose_name='Дата вскрытия'
    )
    storage_place = models.ForeignKey(
        StoragePlace,
        on_delete=models.SET_NULL,
        null=True,
        related_name='lots',
        verbose_name='Место хранения'
    )
    quality_doubt_flag = models.BooleanField(
        default=False,
        verbose_name='Флаг сомнительности качества'
    )
    note = models.TextField(
        blank=True,
        null=True,
        verbose_name='Примечание'
    )
    
    created_at = models.DateTimeField(
        auto_now_add=True,
        verbose_name='Дата создания'
    )
    updated_at = models.DateTimeField(
        auto_now=True,
        verbose_name='Дата обновления'
    )

    class Meta:
        verbose_name = 'Лот'
        verbose_name_plural = 'Лоты'
        ordering = ['-created_at']
        unique_together = ['reagent', 'batch_number']
    
    def __str__(self):
        return f"{self.reagent.name} (серия: {self.batch_number}, срок: {self.expiry_date})"
    
    # def clean(self):
    #     """Валидация: добавление срока годности при создании"""
    #     if self.expiry_date and self.expiry_date < timezone.now().date():
    #         raise ValidationError(
    #             {'expiry_date': 'Срок годности не может быть в прошлом.'}
    #         )
    
    @property
    def is_expired(self):
        """Проверка не истек ли срок годности"""
        if not self.expiry_date:
            return False
        return self.expiry_date < timezone.now().date()

    # @property
    # def remaining_days(self):
    #     """Оставшееся количество дней до истечения срока годности"""
    #     if not self.expiry_date:
    #         return None
    #     delta = self.expiry_date - timezone.now().date()
    #     return delta.days

# Журнал жвижения, обслуживание 

class Receipt(models.Model):
    """ Поступление в лабораторию """
    reagent = models.ForeignKey(
        Reagent,
        on_delete=models.CASCADE,
        related_name='receipts',
        verbose_name='Реактив'
    )
    units_in_box = models.PositiveIntegerField(
        verbose_name='Количество единиц в коробке'
    )
    batch_number = models.CharField(
        max_length=100,
        verbose_name='Номер серии'
    )
    expiry_date = models.DateField(
        verbose_name='Срок годности'
    )
    funding_source = models.ForeignKey(
        FundingSource,
        on_delete=models.SET_NULL,
        null=True,
        related_name='receipts',
        verbose_name='Источник финансирования'
    )
    storage_place = models.ForeignKey(
        StoragePlace,
        on_delete=models.SET_NULL,
        null=True,
        related_name='receipts',
        verbose_name='Место хранения'
    )
    receipt_date = models.DateTimeField(
        default=timezone.now,
        verbose_name='Дата поступления'
    )
    employee = models.ForeignKey(
        Employee,
        on_delete=models.SET_NULL,
        null=True,
        related_name='receipts',
        verbose_name='Сотрудник'
    )
    note = models.TextField(
        blank=True,
        null=True,
        verbose_name='Примечание'
    )

    class Meta:
        verbose_name = 'Поступление'
        verbose_name_plural = 'Поступления'
        ordering = ['-receipt_date']
    
    def __str__(self):
        return f"Поступление {self.reagent.name} ({self.receipt_date})"

class LotMovementJournal(models.Model):
    """ Движение лотов """
    OPERATION_CHOICES = [

        ('receipt', 'Поступление'),
        ('write_off', 'Списание'),
        ('transfer', 'Перемещение'),
        ('opening', 'Открытие коробки'),
        ('inventory', 'Ввод остатков'),

    ]
    
    WRITE_OFF_REASON_CHOICES = [

        ('expired', 'Истек срок годности'),
        ('exhausted', 'Исчерпание'),
        ('defect', 'Брак'),
        ('other', 'Другое'),

    ]
    
    date = models.DateTimeField(
        default=timezone.now,
        verbose_name='Дата операции'
    )
    lot = models.ForeignKey(
        Lot,
        on_delete=models.CASCADE,
        related_name='movements',
        verbose_name='Лот'
    )
    operation = models.CharField(
        max_length=20,
        choices=OPERATION_CHOICES,
        verbose_name='Операция'
    )
    quantity = models.DecimalField(
        max_digits=10,
        decimal_places=2,
        verbose_name='Количество'
    )
    destination_storage = models.ForeignKey(
        StoragePlace,
        on_delete=models.SET_NULL,
        null=True,
        blank=True,
        related_name='incoming_movements',
        verbose_name='Куда ?'
    )
    write_off_reason = models.CharField(
        max_length=20,
        choices=WRITE_OFF_REASON_CHOICES,
        blank=True,
        verbose_name='Причина списания'
    )
    document_number = models.CharField(
        max_length=100,
        blank=True,
        verbose_name='Номер документа'
    )
    document_date = models.DateField(
        null=True,
        blank=True,
        verbose_name='Дата документа'
    )
    employee = models.ForeignKey(
        Employee,
        on_delete=models.SET_NULL,
        null=True,
        related_name='lot_movements',
        verbose_name='Сотрудник'
    )
    note = models.TextField(
        blank=True,
        null=True,
        verbose_name='Примечание'
    )

    class Meta:
        verbose_name = 'Запись журнала движения лотов'
        verbose_name_plural = 'Журнал движения лотов'
        ordering = ['-date']
    
    def __str__(self):
        return f"{self.get_operation_display()} {self.quantity} {self.lot.reagent.name} ({self.date})"
    
    # def clean(self):
    #     """Валидация в зависимости от операции"""
    #     if self.operation == 'transfer' and not self.destination_storage:
    #         raise ValidationError(
    #             {'destination_storage': 'Для перемещения необходимо указать место назначения.'}
    #         )
        
    #     if self.operation == 'write_off' and not self.write_off_reason:
    #         raise ValidationError(
    #             {'write_off_reason': 'Для списания необходимо указать причину.'}
    #         )
    
class AnalyzerMaintenanceJournal(models.Model):
    """ Журнал обслуживания анализатора  """

    PERFORMED_BY_CHOICES = [

        ('lab_employee', 'Сотрудник лаборатории'),
        ('service_engineer', 'Инженер сервиса'),

    ]

    analyzer = models.ForeignKey(
        Analyzer,
        on_delete=models.CASCADE,
        related_name='maintenance_records',
        verbose_name='Анализатор'
    )
    employee = models.ForeignKey(
        'Employee',
        on_delete=models.SET_NULL,
        null=True,
        related_name='analyzer_maintenances',
        verbose_name='Сотрудник лабы'
    )
    date = models.DateTimeField(
        default=timezone.now,
        verbose_name='Дата'
    )
    status = models.CharField(
        max_length=20,
        choices=Analyzer.STATUS_CHOICES,
        verbose_name='Состояние'
    )
    action_description = models.TextField(
        verbose_name='Описание действия'
    )
    performed_by = models.CharField(
        max_length=20,
        choices=PERFORMED_BY_CHOICES,
        default='lab_employee',
        verbose_name='Кем выполнялись'
    )
    planned = models.BooleanField(
        default=False,
        verbose_name='Плановые'
    )
    
    note = models.TextField(
        blank=True,
        null=True,
        verbose_name='Примечание'
    )

    class Meta:
        verbose_name = 'Запись журнала обслуживания анализатора'
        verbose_name_plural = 'Журнал обслуживания анализаторов'
        ordering = ['-date']
    
    def __str__(self):
        return f"Обслуживание {self.analyzer.name} ({self.date})"