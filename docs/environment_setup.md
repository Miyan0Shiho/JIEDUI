# 环境配置说明

## 开发环境

在开发环境中，后端服务和移动端应用运行在同一台机器上。

### 后端服务启动

```bash
cd backend/app
python main.py
```

默认情况下，服务将监听所有网络接口（0.0.0.0）的8000端口。

### 移动端配置

在开发环境中，移动端应用默认连接到`http://localhost:8000/api/v1`。

如果需要在模拟器或真机上运行移动端应用，需要将`localhost`替换为开发机器的实际IP地址。

## 移动端在模拟器/真机上运行

### 获取开发机器IP地址

在终端中运行以下命令获取开发机器的IP地址：

```bash
# macOS/Linux
ifconfig | grep "inet " | grep -v 127.0.0.1

# Windows
ipconfig
```

### 配置移动端应用

在运行移动端应用时，通过环境变量指定API地址：

```bash
flutter run --dart-define=API_BASE_URL=http://YOUR_MACHINE_IP:8000/api/v1
```

将`YOUR_MACHINE_IP`替换为您的实际IP地址。

## 生产环境

在生产环境中，需要将`EnvironmentConfig.prodApiBaseUrl`设置为实际的API地址。

## 环境变量说明

- `HOST`: 后端服务监听的主机地址，默认为`0.0.0.0`
- `PORT`: 后端服务监听的端口，默认为`8000`
- `API_BASE_URL`: 移动端应用连接的API基础地址，默认为`http://localhost:8000/api/v1`