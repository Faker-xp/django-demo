#!/usr/bin/env python
"""
创建示例数据的脚本
运行方式：python create_sample_data.py
"""

import os
import sys
import django
from datetime import date, timedelta
import random

# 设置Django环境
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'myproject.settings')
django.setup()

from school.models import School, Class, Student

def create_sample_data():
    """创建示例数据"""
    print("开始创建示例数据...")
    
    # 创建学校
    schools_data = [
        {
            'name': '北京第一中学',
            'address': '北京市朝阳区建国路88号',
            'phone': '010-12345678',
            'email': 'beijing1@school.edu.cn',
            'principal': '张校长',
            'established_date': date(1950, 9, 1),
            'description': '北京市重点中学，历史悠久，教学质量优秀。'
        },
        {
            'name': '上海实验学校',
            'address': '上海市浦东新区世纪大道100号',
            'phone': '021-87654321',
            'email': 'shanghai@school.edu.cn',
            'principal': '李校长',
            'established_date': date(1985, 3, 15),
            'description': '上海市实验性示范性高中，注重学生全面发展。'
        },
        {
            'name': '深圳外国语学校',
            'address': '深圳市南山区科技园南区',
            'phone': '0755-12345678',
            'email': 'shenzhen@school.edu.cn',
            'principal': '王校长',
            'established_date': date(1990, 9, 1),
            'description': '深圳市重点外国语学校，国际化教育特色鲜明。'
        }
    ]
    
    schools = []
    for school_data in schools_data:
        school, created = School.objects.get_or_create(
            name=school_data['name'],
            defaults=school_data
        )
        schools.append(school)
        if created:
            print(f"创建学校: {school.name}")
        else:
            print(f"学校已存在: {school.name}")
    
    # 创建班级
    grades = ['1', '2', '3', '4', '5', '6', '7', '8', '9', '10', '11', '12']
    grade_names = ['一年级', '二年级', '三年级', '四年级', '五年级', '六年级', 
                   '七年级', '八年级', '九年级', '高一', '高二', '高三']
    
    classes = []
    for school in schools:
        # 每个学校创建3-5个年级的班级
        school_grades = random.sample(grades, random.randint(3, 5))
        
        for grade in school_grades:
            # 每个年级创建2-4个班级
            class_count = random.randint(2, 4)
            for i in range(1, class_count + 1):
                class_obj, created = Class.objects.get_or_create(
                    school=school,
                    grade=grade,
                    class_number=str(i),
                    defaults={
                        'head_teacher': f'老师{random.randint(1, 100)}',
                        'max_students': random.randint(30, 50),
                        'classroom': f'{grade}0{i}教室',
                        'description': f'{grade_names[int(grade)-1]}第{i}班'
                    }
                )
                classes.append(class_obj)
                if created:
                    print(f"创建班级: {class_obj.name}")
                else:
                    print(f"班级已存在: {class_obj.name}")
    
    # 创建学生
    surnames = ['王', '李', '张', '刘', '陈', '杨', '赵', '黄', '周', '吴', 
                '徐', '孙', '胡', '朱', '高', '林', '何', '郭', '马', '罗']
    given_names = ['伟', '芳', '娜', '秀英', '敏', '静', '丽', '强', '磊', '军',
                   '洋', '勇', '艳', '杰', '娟', '涛', '明', '超', '秀兰', '霞']
    
    for class_obj in classes:
        # 每个班级创建15-40个学生
        student_count = random.randint(15, min(40, class_obj.max_students))
        
        for i in range(1, student_count + 1):
            # 生成学生姓名
            surname = random.choice(surnames)
            given_name = random.choice(given_names)
            if random.random() < 0.3:  # 30%概率有两个字的名字
                given_name += random.choice(given_names)
            name = surname + given_name
            
            # 生成学号
            student_id = f"{class_obj.school.id:02d}{int(class_obj.grade):02d}{int(class_obj.class_number):02d}{i:02d}"
            
            # 生成出生日期（12-18岁）
            age = random.randint(12, 18)
            birth_year = date.today().year - age
            birth_date = date(birth_year, random.randint(1, 12), random.randint(1, 28))
            
            # 生成入学日期
            enrollment_date = date.today() - timedelta(days=random.randint(30, 365*3))
            
            student, created = Student.objects.get_or_create(
                student_id=student_id,
                defaults={
                    'name': name,
                    'gender': random.choice(['M', 'F']),
                    'birth_date': birth_date,
                    'class_obj': class_obj,
                    'phone': f"1{random.randint(3000000000, 9999999999)}",
                    'address': f"{random.choice(['北京市', '上海市', '深圳市'])}某区某街道{i}号",
                    'parent_name': f"{surname}先生/女士",
                    'parent_phone': f"1{random.randint(3000000000, 9999999999)}",
                    'enrollment_date': enrollment_date,
                    'is_active': random.choice([True, True, True, False])  # 75%概率在校
                }
            )
            
            if created:
                print(f"创建学生: {student.name} ({student.student_id})")
    
    # 更新班级学生数量
    for class_obj in classes:
        class_obj.current_students = class_obj.students.filter(is_active=True).count()
        class_obj.save(update_fields=['current_students'])
    
    print("\n示例数据创建完成！")
    print(f"创建了 {len(schools)} 个学校")
    print(f"创建了 {len(classes)} 个班级")
    print(f"创建了 {Student.objects.count()} 个学生")
    
    print("\n访问地址:")
    print("前端页面: http://127.0.0.1:8000/")
    print("管理后台: http://127.0.0.1:8000/admin/")
    print("用户名: admin")
    print("密码: admin123")

if __name__ == '__main__':
    create_sample_data()
