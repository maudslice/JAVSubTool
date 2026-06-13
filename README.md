# JAVSubTool — JAV 字幕修复工具箱

集成 [JASNA](https://github.com/rafaelbraz/jasna) 视频修复 + [Faster-Whisper (海南鸡)](https://github.com/TransWithAI/Faster-Whisper-TransWithAI-ChickenRice) 字幕生成，一站式完成 JAV 视频处理工作流。

## 功能

### 工作流模式

三种模式可选（顶部切换）：

- **仅修复** — 调用 `jasna-cli.exe` 进行视频马赛克修复
- **修复+字幕** — 先修复视频，再对修复后的视频生成字幕（默认）
- **仅字幕** — 调用 `infer.exe` 对原始视频生成字幕

### 视频修复（JASNA）

- 读取 JASNA 预设配置（`%APPDATA%\jasna\settings.json`），在 JASNA 里配好的预设直接可用
- 选中预设后可在面板内微调参数，不影响 JASNA 原配置
- 支持：检测模型选择（RF-DETR / YOLO）、检测阈值、FP16、BasicVSR++ 编译、时序重叠、降噪、二次修复（UNet-4x / TVAI / RTX Super Res）、编码质量

### 字幕生成（Whisper）

- 4 个运行模式预设：CPU / GPU 标准 / GPU 低显存 / GPU 高显存批处理
- 自动扫描 `models/` 列出可用 Whisper 模型
- 输出格式：srt / vtt / lrc / txt
- 高级参数：VAD 阈值、segment_merge、批处理、compute_type

### 通用功能

- 拖拽 / 选择 文件 / 文件夹 加入队列（支持音频、视频常见格式，递归扫描）
- 任务队列表格 + 实时进度条 + 阶段状态（等待 → 修复中 → 字幕中 → 完成）
- 实时日志窗口（自动滚动，可保存）
- 输出设置：字幕格式多选、自定义输出目录、修复输出目录和文件名模板
- 设置自动持久化到 `~/.jav_sub_tool/gui_settings.json`
- 右键任务可：打开输出 / 打开源文件位置 / 从队列移除

## 运行

需要：Python 3.11+、[uv](https://docs.astral.sh/uv/)。

```powershell
uv sync
uv run python -m jav_sub_tool
```

或者直接双击 `run.bat`。

## 首次使用

1. 启动后点击工具栏 **设置 jasna-cli.exe…**，选择 JASNA 的 `jasna-cli.exe` 路径
2. 点击 **设置 infer.exe…**，选择 Whisper 海南鸡的 `infer.exe` 路径
3. 两个路径会记住，下次免重复设置

### 工作流示例（修复+字幕）

1. 切换工作流模式为 **修复+字幕**
2. 拖入视频文件到队列
3. 在「修复设置」面板选择 JASNA 预设（或手动调整参数）
4. 在「输出设置」中设置字幕格式和修复输出目录
5. 点击 **开始**
6. 每个文件会依次执行：修复 → 字幕生成，状态栏显示当前阶段

## 目录结构

```
src/jav_sub_tool/
├── app.py                 # QApplication 入口
├── main_window.py         # 主窗口装配 + 工作流引擎
├── constants.py
├── core/
│   ├── infer_runner.py    # infer.exe 子进程封装（ConPTY）
│   ├── jasna_runner.py    # jasna-cli.exe 子进程封装（ConPTY）
│   ├── jasna_presets.py   # 读取 JASNA 的 settings.json 预设
│   ├── task_model.py      # QAbstractTableModel + TaskPhase
│   ├── log_parser.py      # infer.exe stdout 解析
│   ├── presets.py         # 字幕运行模式预设
│   └── settings.py        # gui_settings.json 持久化
└── widgets/
    ├── workflow_bar.py     # 工作流模式选择器
    ├── restore_panel.py   # JASNA 修复设置面板
    ├── drop_area.py       # 拖拽区域
    ├── task_table.py      # 任务队列表格
    ├── log_view.py        # 日志窗口
    ├── output_settings.py # 输出设置（字幕 + 修复）
    ├── advanced_panel.py  # 字幕高级参数
    ├── mode_bar.py        # 字幕模式预设
    └── collapsible.py     # 折叠面板组件
```

## 构建

打包为单文件 `JAVSubTool.exe`（无需 Python 环境即可运行）。

### 准备

```powershell
uv sync --group build    # 安装 PyInstaller
```

### 打包

```powershell
# 双击 build.bat，或手动执行：
uv run pyinstaller --noconfirm --clean jav-sub-tool.spec
```

输出：`dist/JAVSubTool.exe`

### 构建说明

- 使用 PyInstaller 6.x 打包为单文件（`--onefile` 在 `.spec` 中配置）
- `launcher.py` 是打包入口，内部 `import jav_sub_tool.main` 避免相对导入问题
- `theme.qss` 通过 `.spec` 的 `datas` 显式收集，确保暗色主题随 exe 发布
- `pywinpty` 的 native DLL（`conpty.dll`、`winpty.dll` 等）通过 `collect_all("winpty")` 自动收集
- 构建过程中 `ext-ms-win-uiacore-*.dll` 的 warning 可忽略，这些是 Windows API 虚拟 DLL

## 致谢

- [JASNA](https://github.com/rafaelbraz/jasna) — JAV 马赛克修复引擎
- [Faster-Whisper-TransWithAI-ChickenRice](https://github.com/TransWithAI/Faster-Whisper-TransWithAI-ChickenRice) — Whisper 字幕生成（海南鸡版）

## 许可

MIT License — 详见 [LICENSE](LICENSE)
