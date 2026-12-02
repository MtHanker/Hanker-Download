<p align="center">
  <img src="screenshots/hanker-logo.png" alt="Hanker 下载器标志" width="92">
</p>

<h1 align="center">Hanker 下载器</h1>

<p align="center"><strong>面向 Windows 的桌面下载管理器</strong><br>
把浏览器中的文件下载、桌面下载队列和传输进度集中管理。</p>

<p align="center">
  <a href="https://github.com/MtHanker/Hanker-Download/releases/latest"><strong>下载公开版</strong></a> ·
  <a href="docs/GETTING-STARTED.md">安装指南</a> ·
  <a href="https://github.com/MtHanker/Hanker-Download/discussions">交流与建议</a> ·
  <a href="#定制需求">定制需求</a>
</p>

## 项目简介

Hanker 公开版从基础文件下载开始。你可以粘贴一个链接，也可以一次添加多个 HTTP/HTTPS 链接，在同一窗口里查找任务、查看速度、暂停或恢复下载。配套 Chrome / Edge 扩展可把符合条件的浏览器下载交给客户端。

当前公开版为 **0.1.0**，适用于 **Windows 10 / 11 x64**，运行界面需要 **Microsoft Edge WebView2 Runtime**。

![Hanker 下载工作台。左侧按状态筛选，中间显示队列，右侧显示选中任务的进度、速度和文件分段。](screenshots/guide-download-workspace.png)

*界面使用演示任务，图中的速度和连接数仅用于展示。*

## 公开版功能

| 能力 | 使用方式 |
| --- | --- |
| **单条与批量下载** | 从「新建下载」粘贴一条 HTTP/HTTPS 链接，或用「批量添加」提交多条链接 |
| **任务管理** | 按下载状态或文件分类查看，通过文件名或链接搜索，也可以按时间排序和分页 |
| **速度与文件分段** | 查看已下载大小、进度、速度及实际连接情况。aria2 会根据服务端能力选择传输方式 |
| **暂停与恢复** | 支持续传的文件可从已有进度继续。续传和并行分段取决于服务端支持与文件状态 |
| **浏览器交接** | 绑定 Chrome / Edge 扩展后，符合条件的匿名直链可自动交给桌面客户端。登录下载、POST、签名链接和未验证的重定向继续交给浏览器 |
| **安装版与绿色版** | 安装版适合在同一台电脑长期使用。绿色版解压运行，数据放在解压目录下 |

<table>
  <tr>
    <th>批量添加下载</th>
    <th>浏览器扩展</th>
  </tr>
  <tr>
    <td><img src="screenshots/guide-batch-download.png" width="450" alt="批量添加窗口。每行填写一个演示下载地址，并可填写保存目录。"></td>
    <td><img src="screenshots/guide-browser-extension.png" width="260" alt="浏览器扩展面板，展示客户端已连接、接管开关与检查连接按钮。"></td>
  </tr>
</table>

## 下载与安装

| 版本 | 下载 | 适用场景 |
| --- | --- | --- |
| **安装版** | [Windows x64 EXE](https://github.com/MtHanker/Hanker-Download/releases/download/v0.1.0/Hanker-Download-0.1.0-Windows-x64-Setup.exe) | 使用安装向导，安装目录附带配套扩展 |
| **绿色版** | [Windows x64 ZIP](https://github.com/MtHanker/Hanker-Download/releases/download/v0.1.0/Hanker-Download-0.1.0-Windows-x64-Portable.zip) | 完整解压后运行，适合便携使用 |
| **浏览器扩展** | [Chrome / Edge ZIP](https://github.com/MtHanker/Hanker-Download/releases/download/v0.1.0/Hanker-Download-0.1.0-Browser-Extension.zip) | 已安装客户端，单独加载或更新扩展 |
| **文件校验** | [SHA256SUMS.txt](https://github.com/MtHanker/Hanker-Download/releases/download/v0.1.0/SHA256SUMS.txt) | 使用 PowerShell 的 Get-FileHash 核验下载文件 |

1. 运行安装程序，或完整解压绿色版后启动客户端。
2. 在「新建下载」中粘贴普通文件链接，选择保存目录并开始下载。
3. 需要浏览器联动时，加载配套扩展并完成首次绑定，再到扩展弹窗检查连接。

[安装与问题排查](docs/GETTING-STARTED.md) · [版本记录](VERSIONS.md) · [发行说明](https://github.com/MtHanker/Hanker-Download/releases)

## 交流与改进

欢迎分享使用体验、提议界面改进、讨论与其他工具配合的方式。报告问题时，附上客户端与扩展版本、Windows 和浏览器版本、操作步骤及错误提示，便于复现。截图或日志请先移除个人路径、账号信息和带签名的下载链接。

| 想交流什么 | 入口 |
| --- | --- |
| 使用问题、使用经验、功能方向 | [GitHub Discussions](https://github.com/MtHanker/Hanker-Download/discussions) |
| 能复现的故障或具体的改进建议 | [新建 Issue](https://github.com/MtHanker/Hanker-Download/issues/new/choose) |
| 版本更新与下载 | [GitHub Releases](https://github.com/MtHanker/Hanker-Download/releases) |

## 定制需求

如果你有需要长期执行或反复手动处理的下载流程，欢迎讨论定制方案。可沟通的方向如下。

| 方向 | 可讨论的需求 |
| --- | --- |
| **直播录制** | 在授权范围内录制、定时任务、分段保存、录制文件归档 |
| **文案转录** | 将音视频转为带时间戳的文字或字幕，按工作流程导出 |
| **网盘客户端** | 针对有访问权限的网盘，沟通文件队列、保存规则和同步方式 |
| **音乐管理** | 管理已授权或自有音频，整理歌单、标签、封面和歌词 |
| **图书与有声内容** | 导入自有或已授权文件，管理书架、分类和阅读记录 |
| **批量下载与归档** | 从清单导入任务、生成文件名、按类别归档或与现有流程衔接 |

定制内容按平台授权、运行环境与具体流程单独评估。欢迎在 Discussions 发起以 **［定制咨询］** 开头的讨论，简述你希望解决的问题、目前的操作步骤、预计处理规模和希望得到的文件格式。公开讨论使用脱敏示例即可。[发起定制交流](https://github.com/MtHanker/Hanker-Download/discussions/new/choose)

---

[发行维护](RELEASING.md) · [aria2 下载引擎](https://github.com/aria2/aria2)
