from django.contrib import admin
from .models import School, Class, Student


@admin.register(School)
class SchoolAdmin(admin.ModelAdmin):
    list_display = ['name', 'address', 'principal', 'established_date', 'class_count', 'created_at']
    list_filter = ['established_date', 'created_at']
    search_fields = ['name', 'address', 'principal']
    readonly_fields = ['created_at', 'updated_at', 'class_count', 'student_count']
    
    fieldsets = (
        ('基本信息', {
            'fields': ('name', 'address', 'phone', 'email')
        }),
        ('学校信息', {
            'fields': ('principal', 'established_date', 'description')
        }),
        ('统计信息', {
            'fields': ('class_count', 'student_count'),
            'classes': ('collapse',)
        }),
        ('时间信息', {
            'fields': ('created_at', 'updated_at'),
            'classes': ('collapse',)
        }),
    )

    def class_count(self, obj):
        return obj.class_count
    class_count.short_description = '班级数量'

    def student_count(self, obj):
        return obj.student_count
    student_count.short_description = '学生总数'


class StudentInline(admin.TabularInline):
    model = Student
    extra = 0
    fields = ['name', 'student_id', 'gender', 'phone', 'is_active']
    readonly_fields = ['created_at']


@admin.register(Class)
class ClassAdmin(admin.ModelAdmin):
    list_display = ['name', 'school', 'grade', 'class_number', 'head_teacher', 'current_students', 'max_students', 'is_full']
    list_filter = ['school', 'grade', 'created_at']
    search_fields = ['name', 'class_number', 'head_teacher', 'school__name']
    readonly_fields = ['created_at', 'updated_at', 'student_count', 'is_full']
    inlines = [StudentInline]
    
    fieldsets = (
        ('基本信息', {
            'fields': ('school', 'name', 'grade', 'class_number')
        }),
        ('班级信息', {
            'fields': ('head_teacher', 'classroom', 'description')
        }),
        ('学生信息', {
            'fields': ('max_students', 'current_students', 'student_count', 'is_full')
        }),
        ('时间信息', {
            'fields': ('created_at', 'updated_at'),
            'classes': ('collapse',)
        }),
    )

    def student_count(self, obj):
        return obj.student_count
    student_count.short_description = '学生数量'

    def is_full(self, obj):
        return obj.is_full
    is_full.short_description = '是否已满'
    is_full.boolean = True
    is_full.admin_order_field = 'current_students'


@admin.register(Student)
class StudentAdmin(admin.ModelAdmin):
    list_display = ['name', 'student_id', 'class_obj', 'gender', 'phone', 'parent_name', 'is_active', 'enrollment_date']
    list_filter = ['gender', 'is_active', 'class_obj__school', 'class_obj__grade', 'enrollment_date']
    search_fields = ['name', 'student_id', 'phone', 'parent_name', 'class_obj__name']
    readonly_fields = ['created_at', 'updated_at']
    
    fieldsets = (
        ('基本信息', {
            'fields': ('name', 'student_id', 'gender', 'birth_date')
        }),
        ('班级信息', {
            'fields': ('class_obj', 'enrollment_date', 'is_active')
        }),
        ('联系信息', {
            'fields': ('phone', 'address')
        }),
        ('家长信息', {
            'fields': ('parent_name', 'parent_phone')
        }),
        ('时间信息', {
            'fields': ('created_at', 'updated_at'),
            'classes': ('collapse',)
        }),
    )

    def get_queryset(self, request):
        return super().get_queryset(request).select_related('class_obj', 'class_obj__school')


# 自定义admin站点标题
admin.site.site_header = '学校管理系统'
admin.site.site_title = '学校管理'
admin.site.index_title = '欢迎使用学校管理系统'