class EnvironmentConfig {
  // 开发环境配置
  static const String devApiBaseUrl = 'http://localhost:8000/api/v1';
  
  // 生产环境配置（示例）
  static const String prodApiBaseUrl = 'http://your-production-api.com/api/v1';
  
  // 获取当前环境的API基础URL
  static String get apiBaseUrl {
    // 从环境变量读取API基础URL，如果未设置则使用默认值
    // 这允许在运行时通过--dart-define参数指定API地址
    return const String.fromEnvironment('API_BASE_URL', defaultValue: devApiBaseUrl);
  }
}