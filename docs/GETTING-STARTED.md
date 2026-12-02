# 安装及浏览器连接

## 安装或解压

在 [发行页](https://github.com/MtHanker/Hanker-Download/releases/tag/v0.1.0) 选择 Windows x64 安装版或绿色版。绿色版完整解压后运行 Hanker Download Public.exe。Windows 10/11 需要系统 WebView2 Runtime。

## 连接浏览器

1. 打开 chrome://extensions 或 edge://extensions，开启开发者模式。
2. 使用「加载已解压的扩展程序」选择安装或绿色版目录里的 browser-extension，或者选择单独解压的扩展目录。
3. 从扩展管理页复制扩展 ID。在程序目录运行配套的 Connect-Browser.ps1，指定当前扩展与实际 EXE 路径。Edge 使用参数 `-Browser Edge`。

   ```powershell
   .\Connect-Browser.ps1 -ExtensionId '<扩展 ID>' -Executable '.\Hanker Download Public.exe' -Browser Chrome
   ```

4. 启动下载器。在扩展弹窗内点击「检查连接」，开启「接管普通文件下载」。移动绿色版目录后可重新绑定。

程序目录中的实际 EXE 名可能为 hanker-download.exe，请使用实际名称。

## 常见问题

| 现象 | 排查 |
| --- | --- |
| 扩展显示未连接 | 检查程序是否运行，以及 ID、浏览器类型和 EXE 路径是否对应 |
| 浏览器继续下载 | 公开版交接已确认的匿名直链。登录态、签名参数或未验证的请求由浏览器继续处理 |
| 只有一个连接 | 服务端分段支持、文件大小和版本校验会影响并发 |
| 校验值不一致 | 重新从发行页下载，并用 Get-FileHash 核对 SHA256SUMS.txt |
