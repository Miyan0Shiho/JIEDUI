// 日志工具类，提供统一的日志输出功能
// 支持不同级别的日志输出和全局开关控制

bool _enabled = true;

/// 启用或禁用日志输出
void setEnabled({required bool enabled}) {
  _enabled = enabled;
}

/// 输出调试级别日志
void debug(String message) {
  if (_enabled) {
    // ignore: avoid_print
    print('[DEBUG] $message');
  }
}

/// 输出信息级别日志
void info(String message) {
  if (_enabled) {
    // ignore: avoid_print
    print('[INFO] $message');
  }
}

/// 输出警告级别日志
void warning(String message) {
  if (_enabled) {
    // ignore: avoid_print
    print('[WARNING] $message');
  }
}

/// 输出错误级别日志
void error(String message) {
  if (_enabled) {
    // ignore: avoid_print
    print('[ERROR] $message');
  }
}
