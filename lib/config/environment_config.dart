// 环境配置类

class EnvironmentConfig {
  // 开发环境配置
  static const String devApiBaseUrl = 'http://localhost:8000/api/v1';

  // 生产环境配置（示例）
  static const String prodApiBaseUrl = 'http://your-production-api.com/api/v1';

  // 获取当前环境的API基础URL
  static String get apiBaseUrl => devApiBaseUrl;
}
