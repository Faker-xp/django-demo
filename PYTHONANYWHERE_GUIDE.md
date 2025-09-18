# 🆓 PythonAnywhere免费部署指南

## 📖 什么是PythonAnywhere？

PythonAnywhere是一个专门为Python开发者设计的云平台，提供免费的Python Web应用托管服务。

### **免费计划特点：**
- ✅ **完全免费** - 无时间限制
- ✅ **专为Python** - 原生支持Django
- ✅ **内置数据库** - 免费MySQL/PostgreSQL
- ✅ **图形化界面** - 无需命令行操作
- ✅ **稳定可靠** - 运行多年，社区活跃

## 🚀 详细部署步骤

### **第一步：注册账户**
1. 访问 https://pythonanywhere.com
2. 点击 "Create a Beginner account"
3. 填写用户名、邮箱、密码
4. 验证邮箱地址

### **第二步：创建Web应用**
1. 登录后点击顶部 "Web" 标签
2. 点击 "Add a new web app"
3. 选择 "Django" 框架
4. 选择Python版本（推荐3.10+）
5. 点击 "Next"

### **第三步：配置Web应用**
1. 在 "Source code" 部分设置项目路径
2. 在 "WSGI configuration file" 部分配置WSGI
3. 在 "Static files" 部分配置静态文件路径

### **第四步：上传项目文件**
1. 点击 "Files" 标签
2. 导航到您的项目目录
3. 上传所有项目文件
4. 或者使用Git克隆仓库

### **第五步：创建数据库**
1. 点击 "Databases" 标签
2. 选择 "MySQL" 或 "PostgreSQL"
3. 创建新数据库
4. 记录数据库连接信息

### **第六步：配置环境变量**
1. 在Web应用设置中找到 "Environment variables"
2. 添加以下变量：
   ```
   DEBUG=False
   SECRET_KEY=your-secret-key-here
   DATABASE_NAME=your-db-name
   DATABASE_USER=your-username
   DATABASE_PASSWORD=your-password
   DATABASE_HOST=your-username.mysql.pythonanywhere-services.com
   DATABASE_PORT=3306
   ```

### **第七步：运行数据库迁移**
1. 点击 "Consoles" 标签
2. 打开 "Bash console"
3. 运行以下命令：
   ```bash
   cd /home/your-username/your-project
   python manage.py migrate
   python manage.py createsuperuser
   python manage.py collectstatic
   ```

### **第八步：重启Web应用**
1. 返回 "Web" 标签
2. 点击 "Reload" 按钮
3. 等待重启完成

## ⚙️ 配置文件修改

### **settings.py 配置**
```python
import os

# 安全设置
SECRET_KEY = os.environ.get('SECRET_KEY', 'your-secret-key')
DEBUG = os.environ.get('DEBUG', 'False').lower() == 'true'
ALLOWED_HOSTS = ['your-username.pythonanywhere.com']

# 数据库配置
DATABASES = {
    'default': {
        'ENGINE': 'django.db.backends.mysql',
        'NAME': os.environ.get('DATABASE_NAME'),
        'USER': os.environ.get('DATABASE_USER'),
        'PASSWORD': os.environ.get('DATABASE_PASSWORD'),
        'HOST': os.environ.get('DATABASE_HOST'),
        'PORT': os.environ.get('DATABASE_PORT'),
    }
}

# 静态文件配置
STATIC_URL = '/static/'
STATIC_ROOT = '/home/your-username/your-project/staticfiles'

# 媒体文件配置
MEDIA_URL = '/media/'
MEDIA_ROOT = '/home/your-username/your-project/media'
```

### **WSGI 配置**
```python
import os
import sys

# 添加项目路径
path = '/home/your-username/your-project'
if path not in sys.path:
    sys.path.append(path)

# 设置Django设置模块
os.environ['DJANGO_SETTINGS_MODULE'] = 'myproject.settings'

# 导入Django WSGI应用
from django.core.wsgi import get_wsgi_application
application = get_wsgi_application()
```

## 🔧 常见问题解决

### **Q1: 静态文件无法加载？**
**A:** 解决方案：
1. 确保 `STATIC_ROOT` 设置正确
2. 运行 `python manage.py collectstatic`
3. 在Web应用设置中配置静态文件路径

### **Q2: 数据库连接失败？**
**A:** 检查以下几点：
1. 确保数据库已创建
2. 检查环境变量设置
3. 验证数据库连接信息

### **Q3: 应用无法启动？**
**A:** 排查步骤：
1. 查看错误日志
2. 检查Python版本兼容性
3. 确保所有依赖包已安装

### **Q4: 如何更新代码？**
**A:** 更新方法：
1. 上传新文件或使用Git拉取
2. 运行数据库迁移（如果需要）
3. 重启Web应用

## 📊 免费计划限制

### **资源限制：**
- **CPU时间**: 无限制
- **存储空间**: 512MB
- **Web应用**: 1个
- **数据库**: 1个
- **域名**: 提供子域名

### **使用建议：**
- 适合小型项目和个人学习
- 定期清理不需要的文件
- 优化数据库查询减少资源使用
- 使用缓存提高性能

## 🎯 最佳实践

### **代码管理：**
- 使用Git进行版本控制
- 定期备份重要数据
- 保持代码简洁高效

### **性能优化：**
- 使用数据库索引
- 实现页面缓存
- 优化静态文件加载

### **安全设置：**
- 设置强密码
- 定期更新依赖包
- 使用HTTPS（PythonAnywhere自动提供）

## 🎉 总结

PythonAnywhere是部署Django项目的绝佳选择：

✅ **完全免费** - 无任何费用  
✅ **专为Python** - 完美支持Django  
✅ **简单易用** - 图形化界面操作  
✅ **稳定可靠** - 运行多年，社区活跃  
✅ **功能完整** - 包含数据库和静态文件服务  

对于您的学校管理系统项目，PythonAnywhere是最理想的免费部署平台！

---

**下一步：** 注册PythonAnywhere账户，开始您的免费部署之旅！ 🚀
