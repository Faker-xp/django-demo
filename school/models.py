from django.db import models
from django.utils import timezone


class School(models.Model):
    """学校模型"""
    name = models.CharField(max_length=100, verbose_name='学校名称')
    address = models.CharField(max_length=200, verbose_name='学校地址')
    phone = models.CharField(max_length=20, verbose_name='联系电话', blank=True)
    email = models.EmailField(verbose_name='邮箱', blank=True)
    principal = models.CharField(max_length=50, verbose_name='校长姓名', blank=True)
    established_date = models.DateField(verbose_name='建校日期', null=True, blank=True)
    description = models.TextField(verbose_name='学校简介', blank=True)
    created_at = models.DateTimeField(auto_now_add=True, verbose_name='创建时间')
    updated_at = models.DateTimeField(auto_now=True, verbose_name='更新时间')

    class Meta:
        verbose_name = '学校'
        verbose_name_plural = '学校'
        ordering = ['-created_at']

    def __str__(self):
        return self.name

    @property
    def class_count(self):
        """获取该学校的班级数量"""
        return self.classes.count()

    @property
    def student_count(self):
        """获取该学校的学生总数"""
        return sum(cls.student_count for cls in self.classes.all())


class Class(models.Model):
    """班级模型"""
    GRADE_CHOICES = [
        ('1', '一年级'),
        ('2', '二年级'),
        ('3', '三年级'),
        ('4', '四年级'),
        ('5', '五年级'),
        ('6', '六年级'),
        ('7', '七年级'),
        ('8', '八年级'),
        ('9', '九年级'),
        ('10', '高一'),
        ('11', '高二'),
        ('12', '高三'),
    ]

    school = models.ForeignKey(
        School, 
        on_delete=models.CASCADE, 
        related_name='classes',
        verbose_name='所属学校'
    )
    name = models.CharField(max_length=50, verbose_name='班级名称')
    grade = models.CharField(max_length=2, choices=GRADE_CHOICES, verbose_name='年级')
    class_number = models.CharField(max_length=10, verbose_name='班级编号')
    head_teacher = models.CharField(max_length=50, verbose_name='班主任', blank=True)
    max_students = models.PositiveIntegerField(default=50, verbose_name='最大学生数')
    current_students = models.PositiveIntegerField(default=0, verbose_name='当前学生数')
    classroom = models.CharField(max_length=20, verbose_name='教室', blank=True)
    description = models.TextField(verbose_name='班级描述', blank=True)
    created_at = models.DateTimeField(auto_now_add=True, verbose_name='创建时间')
    updated_at = models.DateTimeField(auto_now=True, verbose_name='更新时间')

    class Meta:
        verbose_name = '班级'
        verbose_name_plural = '班级'
        ordering = ['school', 'grade', 'class_number']
        unique_together = ['school', 'grade', 'class_number']  # 同一学校同一年级班级编号唯一

    def __str__(self):
        return f"{self.school.name} - {self.get_grade_display()}{self.class_number}班"

    @property
    def student_count(self):
        """获取该班级的学生数量"""
        return self.current_students

    @property
    def is_full(self):
        """判断班级是否已满"""
        return self.current_students >= self.max_students

    def save(self, *args, **kwargs):
        # 自动生成班级名称
        if not self.name and self.grade and self.class_number:
            self.name = f"{self.get_grade_display()}{self.class_number}班"
        super().save(*args, **kwargs)


class Student(models.Model):
    """学生模型（扩展功能）"""
    GENDER_CHOICES = [
        ('M', '男'),
        ('F', '女'),
    ]

    name = models.CharField(max_length=50, verbose_name='学生姓名')
    student_id = models.CharField(max_length=20, unique=True, verbose_name='学号')
    gender = models.CharField(max_length=1, choices=GENDER_CHOICES, verbose_name='性别')
    birth_date = models.DateField(verbose_name='出生日期', null=True, blank=True)
    class_obj = models.ForeignKey(
        Class, 
        on_delete=models.CASCADE, 
        related_name='students',
        verbose_name='所在班级'
    )
    phone = models.CharField(max_length=20, verbose_name='联系电话', blank=True)
    address = models.CharField(max_length=200, verbose_name='家庭住址', blank=True)
    parent_name = models.CharField(max_length=50, verbose_name='家长姓名', blank=True)
    parent_phone = models.CharField(max_length=20, verbose_name='家长电话', blank=True)
    enrollment_date = models.DateField(default=timezone.now, verbose_name='入学日期')
    is_active = models.BooleanField(default=True, verbose_name='是否在校')
    created_at = models.DateTimeField(auto_now_add=True, verbose_name='创建时间')
    updated_at = models.DateTimeField(auto_now=True, verbose_name='更新时间')

    class Meta:
        verbose_name = '学生'
        verbose_name_plural = '学生'
        ordering = ['class_obj', 'student_id']

    def __str__(self):
        return f"{self.name} ({self.student_id})"

    def save(self, *args, **kwargs):
        super().save(*args, **kwargs)
        # 更新班级学生数量
        self.class_obj.current_students = self.class_obj.students.filter(is_active=True).count()
        self.class_obj.save(update_fields=['current_students'])

    def delete(self, *args, **kwargs):
        class_obj = self.class_obj
        super().delete(*args, **kwargs)
        # 更新班级学生数量
        class_obj.current_students = class_obj.students.filter(is_active=True).count()
        class_obj.save(update_fields=['current_students'])