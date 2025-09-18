# 学校管理系统

这是一个基于Django开发的学校管理系统，包含学校、班级、学生的完整管理功能。

## 功能特性

### 🏫 学校管理
- 学校基本信息管理（名称、地址、联系方式等）
- 学校统计信息（班级数量、学生总数）
- 学校详情页面展示

### 🎓 班级管理
- 班级信息管理（班级名称、年级、班主任等）
- 班级容量管理（最大学生数、当前学生数）
- 班级状态显示（是否已满）

### 👨‍🎓 学生管理
- 学生基本信息管理（姓名、学号、性别等）
- 学生联系信息（电话、地址、家长信息）
- 学生状态管理（在校/离校）

### 🔧 管理功能
- Django Admin后台管理
- 数据统计和展示
- 响应式Web界面
- API接口支持

## 技术栈

- **后端**: Django 5.2.6
- **数据库**: SQLite（可切换MySQL/PostgreSQL）
- **前端**: Bootstrap 5 + HTML5
- **Python**: 3.13+

## 项目结构

```
myproject/
├── manage.py                 # Django管理脚本
├── myproject/               # 项目配置目录
│   ├── settings.py          # 项目设置
│   ├── urls.py             # 主URL配置
│   └── ...
├── school/                  # 学校管理应用
│   ├── models.py           # 数据模型
│   ├── views.py            # 视图函数
│   ├── admin.py            # 管理后台配置
│   ├── urls.py             # 应用URL配置
│   └── templates/          # 模板文件
│       └── school/
│           ├── base.html
│           ├── index.html
│           ├── school_list.html
│           ├── school_detail.html
│           ├── class_list.html
│           ├── class_detail.html
│           ├── student_list.html
│           └── student_detail.html
├── create_sample_data.py    # 示例数据创建脚本
└── README.md               # 项目说明文档
```

## 数据模型

### School（学校）
- 基本信息：名称、地址、电话、邮箱
- 管理信息：校长、建校日期、简介
- 时间戳：创建时间、更新时间

### Class（班级）
- 关联信息：所属学校（外键）
- 基本信息：班级名称、年级、班级编号
- 管理信息：班主任、教室、最大容量
- 统计信息：当前学生数

### Student（学生）
- 关联信息：所在班级（外键）
- 基本信息：姓名、学号、性别、出生日期
- 联系信息：电话、地址、家长信息
- 状态信息：入学日期、在校状态

## 快速开始

### 1. 环境准备
```bash
# 激活虚拟环境
source myenv/bin/activate

# 安装依赖（如果需要）
pip install django
```

### 2. 数据库迁移
```bash
# 创建迁移文件
python manage.py makemigrations

# 应用迁移
python manage.py migrate
```

### 3. 创建超级用户
```bash
python manage.py createsuperuser
```

### 4. 创建示例数据（可选）
```bash
python create_sample_data.py
```

### 5. 启动开发服务器
```bash
python manage.py runserver
```

### 6. 访问应用
- 前端页面: http://127.0.0.1:8000/
- 管理后台: http://127.0.0.1:8000/admin/
- 默认账号: admin / admin123

## 数据库配置

### SQLite（默认）
无需额外配置，开箱即用。

### MySQL
1. 安装MySQL驱动：
```bash
pip install mysqlclient
```

2. 修改 `settings.py` 中的数据库配置：
```python
DATABASES = {
    'default': {
        'ENGINE': 'django.db.backends.mysql',
        'NAME': 'school_management',
        'USER': 'your_username',
        'PASSWORD': 'your_password',
        'HOST': 'localhost',
        'PORT': '3306',
        'OPTIONS': {
            'charset': 'utf8mb4',
        },
    }
}
```

### PostgreSQL
1. 安装PostgreSQL驱动：
```bash
pip install psycopg2-binary
```

2. 修改 `settings.py` 中的数据库配置：
```python
DATABASES = {
    'default': {
        'ENGINE': 'django.db.backends.postgresql',
        'NAME': 'school_management',
        'USER': 'your_username',
        'PASSWORD': 'your_password',
        'HOST': 'localhost',
        'PORT': '5432',
    }
}
```

## 页面功能

### 首页 (/)
- 系统统计概览
- 学校列表展示
- 快速操作入口

### 学校管理
- `/schools/` - 学校列表
- `/schools/<id>/` - 学校详情

### 班级管理
- `/classes/` - 班级列表
- `/classes/<id>/` - 班级详情

### 学生管理
- `/students/` - 学生列表
- `/students/<id>/` - 学生详情

### 管理后台
- `/admin/` - Django Admin界面
- 支持所有模型的增删改查操作

## API接口

### 统计数据
- `GET /api/school-stats/` - 获取学校统计数据

### 班级信息
- `GET /api/schools/<id>/classes/` - 获取指定学校的班级信息

## 示例数据

系统已预置示例数据：
- 3所学校（北京第一中学、上海实验学校、深圳外国语学校）
- 35个班级（涵盖不同年级）
- 904名学生（包含完整信息）

## 开发说明

### 添加新功能
1. 在 `models.py` 中定义数据模型
2. 在 `views.py` 中创建视图函数
3. 在 `urls.py` 中配置URL路由
4. 创建对应的HTML模板
5. 在 `admin.py` 中注册管理界面

### 自定义样式
- 修改 `templates/school/base.html` 中的CSS样式
- 使用Bootstrap 5组件和工具类
- 支持响应式设计

### 数据库操作
```bash
# 创建迁移
python manage.py makemigrations

# 应用迁移
python manage.py migrate

# 查看迁移状态
python manage.py showmigrations

# 进入Django shell
python manage.py shell
```

## 部署建议

### 生产环境配置
1. 设置 `DEBUG = False`
2. 配置 `ALLOWED_HOSTS`
3. 使用生产级数据库（MySQL/PostgreSQL）
4. 配置静态文件服务
5. 使用WSGI服务器（如Gunicorn）
6. 配置反向代理（如Nginx）

### 安全建议
1. 修改默认SECRET_KEY
2. 使用HTTPS
3. 配置CSRF保护
4. 设置适当的权限控制
5. 定期备份数据库

## 许可证

MIT License

## 联系方式

如有问题或建议，请通过以下方式联系：
- 邮箱: your-email@example.com
- GitHub: your-github-username

---

**注意**: 这是一个演示项目，生产环境使用前请进行充分的安全配置和测试。
