from django.shortcuts import render, get_object_or_404
from django.http import JsonResponse
from django.db.models import Count
from .models import School, Class, Student


def index(request):
    """首页 - 显示学校统计信息"""
    schools = School.objects.all()
    total_schools = schools.count()
    total_classes = Class.objects.count()
    total_students = Student.objects.filter(is_active=True).count()
    
    # 获取每个学校的基本信息
    school_stats = []
    for school in schools:
        school_stats.append({
            'school': school,
            'class_count': school.class_count,
            'student_count': school.student_count,
        })
    
    context = {
        'total_schools': total_schools,
        'total_classes': total_classes,
        'total_students': total_students,
        'school_stats': school_stats,
    }
    return render(request, 'school/index.html', context)


def school_list(request):
    """学校列表页面"""
    schools = School.objects.all().prefetch_related('classes')
    context = {
        'schools': schools,
    }
    return render(request, 'school/school_list.html', context)


def school_detail(request, school_id):
    """学校详情页面"""
    school = get_object_or_404(School, id=school_id)
    classes = school.classes.all().prefetch_related('students')
    
    # 按年级分组班级
    grade_groups = {}
    for class_obj in classes:
        grade = class_obj.get_grade_display()
        if grade not in grade_groups:
            grade_groups[grade] = []
        grade_groups[grade].append(class_obj)
    
    context = {
        'school': school,
        'grade_groups': grade_groups,
        'total_classes': classes.count(),
        'total_students': sum(cls.student_count for cls in classes),
    }
    return render(request, 'school/school_detail.html', context)


def class_list(request):
    """班级列表页面"""
    classes = Class.objects.select_related('school').all()
    
    # 按学校分组
    school_groups = {}
    for class_obj in classes:
        school_name = class_obj.school.name
        if school_name not in school_groups:
            school_groups[school_name] = []
        school_groups[school_name].append(class_obj)
    
    context = {
        'school_groups': school_groups,
        'total_classes': classes.count(),
    }
    return render(request, 'school/class_list.html', context)


def class_detail(request, class_id):
    """班级详情页面"""
    class_obj = get_object_or_404(Class, id=class_id)
    students = class_obj.students.filter(is_active=True)
    
    # 统计信息
    male_count = students.filter(gender='M').count()
    female_count = students.filter(gender='F').count()
    
    context = {
        'class_obj': class_obj,
        'students': students,
        'male_count': male_count,
        'female_count': female_count,
        'total_students': students.count(),
    }
    return render(request, 'school/class_detail.html', context)


def student_list(request):
    """学生列表页面"""
    students = Student.objects.filter(is_active=True).select_related('class_obj', 'class_obj__school')
    
    # 按班级分组
    class_groups = {}
    for student in students:
        class_name = str(student.class_obj)
        if class_name not in class_groups:
            class_groups[class_name] = []
        class_groups[class_name].append(student)
    
    context = {
        'class_groups': class_groups,
        'total_students': students.count(),
    }
    return render(request, 'school/student_list.html', context)


def student_detail(request, student_id):
    """学生详情页面"""
    student = get_object_or_404(Student, id=student_id)
    
    # 获取同班同学
    classmates = Student.objects.filter(
        class_obj=student.class_obj,
        is_active=True
    ).exclude(id=student_id)
    
    context = {
        'student': student,
        'classmates': classmates,
    }
    return render(request, 'school/student_detail.html', context)


def api_school_stats(request):
    """API接口 - 获取学校统计数据"""
    schools = School.objects.annotate(
        class_count=Count('classes'),
        student_count=Count('classes__students', filter=models.Q(classes__students__is_active=True))
    )
    
    data = []
    for school in schools:
        data.append({
            'id': school.id,
            'name': school.name,
            'class_count': school.class_count,
            'student_count': school.student_count,
        })
    
    return JsonResponse({
        'schools': data,
        'total_schools': len(data),
        'total_classes': sum(item['class_count'] for item in data),
        'total_students': sum(item['student_count'] for item in data),
    })


def api_class_by_school(request, school_id):
    """API接口 - 获取指定学校的班级信息"""
    school = get_object_or_404(School, id=school_id)
    classes = school.classes.all()
    
    data = []
    for class_obj in classes:
        data.append({
            'id': class_obj.id,
            'name': class_obj.name,
            'grade': class_obj.get_grade_display(),
            'class_number': class_obj.class_number,
            'head_teacher': class_obj.head_teacher,
            'student_count': class_obj.student_count,
            'max_students': class_obj.max_students,
            'is_full': class_obj.is_full,
        })
    
    return JsonResponse({
        'school_name': school.name,
        'classes': data,
        'total_classes': len(data),
    })