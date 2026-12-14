# 训练环境与上游项目

此目录独立于编辑器。每个组件保留自身的许可证和版权声明。使用、修改或再分发时请查看相应许可。权重来自 Ultralytics 的公开发行版，不含用户数据集或自训模型。

| 组件 | 版本及来源 | 目录 |
| --- | --- | --- |
| Python x64 | [3.11.9 嵌入版](https://www.python.org/downloads/release/python-3119/) | 根目录 LICENSE.txt |
| PyTorch、TorchVision | [2.11.0 CPU、0.26.0 CPU](https://download.pytorch.org/whl/cpu/) | cpu |
| Ultralytics | [8.4.37 源码](https://github.com/ultralytics/ultralytics/tree/v8.4.37) · [AGPL-3.0](https://www.gnu.org/licenses/agpl-3.0.html) | Lib/site-packages/ultralytics |
| Ultralytics THOP | [2.2.5 发布文件和源码](https://pypi.org/project/ultralytics-thop/2.2.5/#files) | Lib/site-packages/ultralytics_thop-2.2.5.dist-info |
| YOLO11n / YOLO26n | [yolo11n.pt](https://github.com/ultralytics/assets/releases/download/v8.3.0/yolo11n.pt) · [yolo26n.pt](https://github.com/ultralytics/assets/releases/download/v8.4.0/yolo26n.pt) · [Ultralytics 许可说明](https://www.ultralytics.com/license) | weights |

所有 Python 包均取自原始 wheel。wheels.lock.json 列出版本、原始 URL 和 SHA-256。许可文件随各包保存在原有的 dist-info 目录或包目录内。安装器可按用户选择另外下载 PyTorch 官方 CUDA 12.8 版 torch 和 torchvision，基础包不含 CUDA 库。
