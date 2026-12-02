# 发行维护

1. 从独立的公开构建目录打包，审核进入包内的源文件、可执行文件、依赖和扩展权限。
2. 在隔离的 Windows 环境分别验证安装、绿色版启动、浏览器连接、下载和卸载。确认客户端与扩展版本一致。
3. 在同一个 GitHub Release 上传 EXE、绿色版 ZIP、扩展 ZIP 和 SHA256SUMS。发行说明注明系统要求与变更。
4. 下载远程资产，复核 SHA-256 后发布。历史版本索引记录版本与日期，重建成功后补同版本资产。
5. 使用演示数据更新项目截图。审核截图、Git 提交和 ZIP 内容中的个人记录、环境路径、密钥、账户数据及仅供本地使用的适配模块。

## 公开包隐私检查

在隔离的构建环境编译 Rust 和前端，重映射本机源码与依赖路径。公开构建的模块清单应明确列出桌面端入口、扩展脚本和配套资源。逐个检查安装器的解包目录、绿色版 ZIP 和单独的插件 ZIP。

```powershell
python tools/check-public-payload.py .\Hanker-Portable.zip
python tools/check-public-payload.py .\Hanker-Browser-Extension.zip
python tools/check-public-payload.py .\ExtractedInstaller
```

脚本只报告风险类型与数量。通过后还需要审核发行依赖、嵌套资源、源码和扩展权限，并在独立 Windows 用户环境测试。
