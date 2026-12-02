# 安装、连接与问题排查

## Windows 安装

在 [0.1.0 发行页](https://github.com/MtHanker/Hanker-Download/releases/tag/v0.1.0) 下载 EXE 或绿色版 ZIP。运行 EXE 完成安装，或完整解压 ZIP，再运行 HankerDownload.exe。绿色版默认保存到解压目录下的 Downloads，可从客户端更改保存位置。

## Chrome 和 Edge

在客户端点击「连接浏览器」。打开 chrome://extensions 或 edge://extensions，开启开发者模式，用「加载已解压的扩展程序」选择含 manifest.json 的目录。右键下载链接发送到 Hanker，再在客户端确认添加。移动绿色版后可再次点击「连接浏览器」更新路径。

## 问题排查

| 现象 | 排查 |
| --- | --- |
| 浏览器无法打开客户端 | 重新在当前程序目录的 Hanker 内点「连接浏览器」，再试右键发送 |
| 下载在等待 | 首版最多三项并行，其余任务会排队 |
| 只显示已下载大小 | 服务器可能没有返回文件总大小 |
| 下载失败 | 检查网络和链接是否过期，并确认是浏览器可访问的普通 HTTP/HTTPS 文件链接 |

可用 PowerShell 的 Get-FileHash 核对 SHA-256，校验值随发行包提供。
