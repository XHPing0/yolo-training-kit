# XM YOLO 训练套件

Windows 10 / 11 x64 的独立训练环境，包含 Python 3.11.9、PyTorch 2.11.0 CPU、TorchVision 0.26.0、Ultralytics 8.4.37、ONNX 导出依赖和 YOLO11n、YOLO26n 官方权重。

## 在 XM 中安装

在 XM v2.3.1 或更新版本中，先打开或新建一个工作流，点击「YOLO训练」。在工作台右上角点「训练套件未配置」，再点「选择目录并安装」。程序会自动下载、校验、解压和检测。GitHub 下载失败时自动尝试 Gitee，使用已安装的套件无需联网。

- [GitHub 发行版](https://github.com/XHPing0/yolo-training-kit/releases/tag/v1.0.0) · [Gitee 发行版](https://gitee.com/xiaoming1129/yolo-training-kit/releases/tag/v1.0.0)
- [完整 ZIP](https://github.com/XHPing0/yolo-training-kit/releases/download/v1.0.0/xm-yolo-1.0.0-win-x64.zip) · [分卷和完整 ZIP 的 SHA-256](manifest.json)
- 基础包约 329 MiB，建议预留 2 GiB。自选 NVIDIA 加速时还需要从 PyTorch 官方下载 CUDA 12.8 版 torch 和 torchvision。请预留 10 GiB 并安装兼容驱动。
- 离线安装 CPU 版时，点击「导入 ZIP」选择完整 ZIP，或将同版本的 .001 至 .005 分卷放在同一目录，选择第一个 .zip.001 分卷，XM 将自动合并、校验并安装。旧版编辑器可以用 7-Zip 打开 .001 解压，再选择已有套件目录。

## 构建和来源

使用 Python 3.11 执行 `python build.py build`。脚本按 [依赖清单](wheels.lock.json) 下载和验证原始文件，在 build/delivery 生成 ZIP、分卷和清单。发布压缩包的哈希以对应发行版为准。

详见 [第三方组件及许可](THIRD_PARTY.md)。本仓库只提供训练环境，不包含编辑器、个人工作流、账号设置或训练数据。
