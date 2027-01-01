# Calculator for Starium

这是独立 Git 工程，不属于 Starium 系统默认应用。应用代码来自固定的上游 [Calculator-Flutter](https://github.com/rohanps630/Calculator-Flutter/tree/0e1601ef651282fd101fe8e4bcc4644ea9c4a6c6)，许可为 Unlicense。完整来源、固定依赖和制品哈希见 [docs/upstream.json](docs/upstream.json)。

## 目录

- `lib/`：上游 Dart 应用源码（必要的 Starium/新 Flutter 版本适配随应用保留）。
- `pubspec.yaml`、`pubspec.lock`：上游依赖定义和锁文件。
- `starium/app.json`：SAP 应用身份、窗口尺寸、图标；不申请额外权限。
- `starium/dependencies.json`：曾实际通过 ARM64 AOT 的运行时依赖版本和 SHA256，用于共享构建器精确取包。
- `licenses/`：额外字体许可；上游 LICENSE 保持原样。
- `tests/`：确定的交互脚本和真实窗口输出像素断言。

## 独立构建

本工程通过独立 `flutter-starium` 工具共享同一 Flutter embedder，无须在系统主仓复制 runner。共享构建器、固定 ARM64 Flutter 3.50.4/Dart 3.14.4 工具链就绪后预期在本工程根目录执行：

```sh
flutter build starium --release --no-pub
```

**当前独立工程尚未重新构建。** 原型以前由同一固定引擎实测通过，详见 [验证记录](docs/validation.md)。等待独立工具就绪，重新生成签名 SAP，再复验真实 ARM64 fixture。测试用引擎不可作为已审计的正式发行制品；不得把开发测试签名或私钥纳入源仓、正式信任。构建缓存和 SAP 产物不入 Git。

## 测试

共享 runner 运行 `tests/window-events.txt` 的固定输入序列，并生成 PPM 帧。随后执行：

```sh
python3 tests/verify-frames.py /path/to/fixture/frames
```

本测试需要 Pillow、NumPy、Tesseract OCR，只属于开发测试环境。

## 本应用的兼容改动

保留原运算逻辑、界面和主题。由于桌面窗口可以扩大，将原先根据整窗宽度计算的五行按键改为依据实际内容区域计算；针对固定 Flutter 3.50.4 的 `IconData` final 限制，七个已经使用的 Font Awesome 字形改为相同字体、相同码位的标准 `IconData`。三个 Dart 文件的改动见 [固定上游适配差异](docs/starium-adaptation.patch)。Pretendard Regular/SemiBold 与已核验官方 v1.3.1 字体一致，并附 OFL；其余应用依赖许可也独立保留。

## 应用图标

公开源项目使用原创几何计算器图标，不使用 Flutter 商标标识。
在本工程根目录运行 `python3 starium/generate-icon.py`（开发测试环境需要 Pillow）可重新生成 192×192 的 PNG。原始上游图标仅在历史验收候选中使用；来源与新图标 SHA256 见 [上游来源记录](docs/upstream.json)。本工程依照上游 Unlicense 发布源码。
