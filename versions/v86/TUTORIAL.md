# v86 部署教程

> 只想直接体验，可以下载版本页里网盘的 0.4.3 单机全量包，按包内说明运行。本页讲自己部署服务端。完整、随版本更新的说明以上游手册为准：
> [服务端发布与运行手册](https://github.com/Gloria-GK-406/DNF-Server-86-Version/blob/main/Document/server-ci-release.md)、
> [登录网关接口](https://github.com/Gloria-GK-406/DNF-Server-86-Version/blob/main/Document/GateApi.md)、
> [GM 后台手册](https://github.com/Gloria-GK-406/DNF-Server-86-Version/blob/main/Document/gm-web-admin.md)。

## 0. 你需要准备

- 系统 / 运行环境：Windows x64，或 Linux x64（需系统自带 glibc、ICU、OpenSSL）。发布包自带 .NET 运行时，无需另装 .NET。
- 下载文件：上游 Release 中的 `DNF-JP-86-Server-<版本>-win-x64.zip` 或 `DNF-JP-86-Server-<版本>-linux-x64.tar.gz`，以及同名 `.sha256`。
- 依赖 / 前置：自行合法持有的 86 版本客户端与 `Script.pvf`（本仓库与上游都不提供）。
- 预计耗时：10 分钟。

## 1. 下载与校验

1. 打开 [上游 Releases](https://github.com/Gloria-GK-406/DNF-Server-86-Version/releases)，下载对应平台压缩包与 `.sha256`。
2. 核对 SHA256：
   - Linux：`sha256sum -c DNF-JP-86-Server-<版本>-linux-x64.tar.gz.sha256`
   - Windows（PowerShell）：`Get-FileHash .\DNF-JP-86-Server-<版本>-win-x64.zip -Algorithm SHA256`，与 `.sha256` 文件内容对比。

## 2. 安装运行环境

解压即可，压缩包带单一顶层目录。Linux tar 包保留可执行权限。

## 3. 配置

- 把 `Script.pvf` 放到程序目录下的 `Data/Pvf/Script.pvf`，或用环境变量 `PVF_ARCHIVE_PATH` 指定。
- 数据库默认是程序目录下的 `Data/dfo-server.db`（SQLite），可用 `Database__Path` 指定其他位置。
- 游戏服务、登录网关、GM 后台默认都关闭，按需在 `appsettings.json` 中开启，或用环境变量（键名用双下划线）：
  - `Networking__Enabled=true`：游戏服务
  - `GmWeb__Enabled=true`：GM 后台
  - `LauncherAuth__Enabled=true`：登录网关，同时必须设置 `LauncherAuth__GateToken`，否则网关接口一律返回 404
- GM 管理员由部署时的初始化配置首次创建，见 GM 后台手册。

## 4. 启动

- Linux：`Networking__Enabled=true GmWeb__Enabled=true ./Dfo.Server.Host`
- Windows：设置好环境变量或 `appsettings.json` 后运行 `Dfo.Server.Host.exe`

## 5. 验证：怎么算跑通

- GM 后台：浏览器打开 `http://127.0.0.1:18081/gm/`，能看到登录页。
- 登录：按登录网关接口说明注册账号并登录。
- 频道 / 进入游戏：客户端连上后能选角、进城镇。
- 验证结果记录：请附服务端版本号（Release tag）与平台。

## 常见问题

| 现象 | 原因 | 解决 |
| --- | --- | --- |
| 网关接口全部 404 | 开启了 `LauncherAuth` 但没配 `LauncherAuth__GateToken` | 按登录网关接口说明生成并配置 token |
| 启动后什么服务都没监听 | 各服务默认关闭 | 开启 `Networking__Enabled` 等开关 |
| 新版本打不开旧数据库 | 数据库结构版本不符 | 停服后运行包内 `tools/DbMigrate/DbMigrate <数据库路径>` |

## 回滚 / 卸载

- 升级前保留旧版本目录；迁移工具会在迁移前自动备份数据库，回滚时换回旧程序与备份库。
- 卸载：删除程序目录即可。数据库若放在外部路径，需另行删除。
