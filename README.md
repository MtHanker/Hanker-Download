# Hanker 下载器

**面向 Windows 的桌面下载管理器。** 在一个队列里添加链接、管理多个任务、查看传输速度与进度。配套的 Chrome / Edge 扩展把网页中的下载操作和进度连接到桌面端。

[发行与下载](https://github.com/MtHanker/Hanker-Download/releases) · [历史版本索引](VERSIONS.md) · [安装与问题排查](docs/GETTING-STARTED.md) · [发行维护](RELEASING.md)

## 可以做什么

| 能力 | 说明 |
| --- | --- |
| 下载队列 | 添加直链、批量添加、暂停和恢复任务，在列表查看进度、速度和状态 |
| 分段传输 | 对支持分段的服务器使用多连接下载，任务详情显示已下载数据与连接情况 |
| 分类和查找 | 按任务状态或类别查看文件，用文件名或链接搜索，用合集整理一组下载 |
| 浏览器联动 | 通过配套扩展提交下载，在网页内查看可拖动的进度窗 |
| 保存与预览 | 自定义保存目录，从任务详情查看文件和可预览的内容 |

上表介绍产品目前的下载模块。较早版本的功能、系统要求和插件兼容性以各自发行说明为准。

## 获取软件

| 文件 | 适合的使用方式 |
| --- | --- |
| Windows x64 安装程序（EXE） | 常规安装，按安装向导配置程序 |
| Windows x64 绿色版（ZIP） | 解压后独立运行，启动方式以包内说明为准 |
| 浏览器扩展（ZIP） | 手动加载到 Chrome 或 Edge，请配对发行说明列出的客户端版本 |
| SHA256SUMS | 下载后用 PowerShell 核验文件完整性 |

打开 [Releases](https://github.com/MtHanker/Hanker-Download/releases)，按版本展开 **Assets**。目前版本索引已发布，公开下载资产仍在审核。历史索引中的版本可用来核对版本号与时间。

## 界面预览

以下截图使用演示任务，分别展示桌面下载管理和网页下载状态。较早版本的界面可能有所不同。

![Hanker 桌面端下载队列与分段详情](screenshots/desktop-segments-demo.png)

<img src="screenshots/browser-progress.png" alt="网页内的下载进度浮窗" width="330">

## 反馈问题

反馈时附上软件和浏览器扩展的版本号、Windows 版本、操作步骤及错误提示。请使用演示地址或经脱敏的日志。[问题反馈](https://github.com/MtHanker/Hanker-Download/issues)
