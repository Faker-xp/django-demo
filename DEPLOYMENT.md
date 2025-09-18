# 🚀 Django项目部署到Railway指南

## 📋 部署前准备

### 1. 确保项目文件完整
- ✅ `requirements.txt` - Python依赖包
- ✅ `Procfile` - 启动命令
- ✅ `runtime.txt` - Python版本
- ✅ `settings.py` - 已配置生产环境

### 2. 推送到GitHub
```bash
cd myproject
git add .
git commit -m "准备部署到Railway"
git push origin main
```

## 🎯 Railway部署步骤

### 第一步：注册Railway
1. 访问 https://railway.app
2. 点击 "Start a New Project"
3. 选择 "Login with GitHub"
4. 授权Railway访问您的GitHub仓库

### 第二步：创建项目
1. 点击 "New Project"
2. 选择 "Deploy from GitHub repo"
3. 选择您的Django项目仓库
4. 点击 "Deploy Now"

### 第三步：配置环境变量
在Railway项目设置中添加以下环境变量：

```
DEBUG=False
SECRET_KEY=your-secret-key-here
ALLOWED_HOSTS=your-app-name.railway.app
```

### 第四步：添加数据库
1. 在Railway项目中点击 "New"
2. 选择 "Database" > "PostgreSQL"
3. Railway会自动创建数据库并设置DATABASE_URL环境变量

### 第五步：运行数据库迁移
1. 在Railway项目中选择您的Web服务
2. 点击 "Deployments" 标签
3. 点击 "View Logs" 查看部署日志
4. 如果需要，可以在Railway控制台运行：
   ```bash
   python manage.py migrate
   python manage.py createsuperuser
   ```

## 🌐 访问您的应用

部署完成后，Railway会提供一个URL，格式如：
`https://your-app-name.railway.app`

## 🔧 常见问题解决

### 1. 静态文件问题
如果静态文件无法加载，在settings.py中添加：
```python
MIDDLEWARE = [
    'django.middleware.security.SecurityMiddleware',
    'whitenoise.middleware.WhiteNoiseMiddleware',  # 添加这行
    # ... 其他中间件
]
```

### 2. 数据库连接问题
确保Railway已自动设置DATABASE_URL环境变量

### 3. 部署失败
检查Railway日志，常见原因：
- requirements.txt中的包版本不兼容
- 缺少必要的环境变量
- 数据库迁移失败

## 📊 监控和维护

### 查看日志
- 在Railway项目中选择Web服务
- 点击 "Deployments" > "View Logs"

### 重启服务
- 在Railway项目中选择Web服务
- 点击 "Settings" > "Restart"

### 更新代码
- 推送新代码到GitHub
- Railway会自动重新部署

## 💰 费用说明

- 免费额度：每月$5信用
- 小型Django项目通常不会超出免费额度
- 可以随时升级到付费计划

## 🎉 部署完成

恭喜！您的Django项目现在已经在线运行了！

访问您的应用URL，您应该能看到学校管理系统的主页。
