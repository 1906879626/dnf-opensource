# v86

| 项目 | 内容 |
| --- | --- |
| 状态 | 可运行 |
| 维护人 | @Gloria-GK-406 |
| 工作分支 | `version/86` |
| 基线来源 | 自研服务端 [DNF-Server-86-Version](https://github.com/Gloria-GK-406/DNF-Server-86-Version)（.NET 10 从零实现，AGPL-3.0），对应 86 版本客户端 |
| 基线校验 | 见上游 Release 附带的 `.sha256` 文件与本目录 [manifest.json](manifest.json) |
| 成品下载 | 服务端：[上游 Releases](https://github.com/Gloria-GK-406/DNF-Server-86-Version/releases)（当前 `v0.4.3`，Windows / Linux 自包含包）<br>服务端与 0.4.3 单机全量包：[百度网盘](https://pan.baidu.com/s/1mJx2ukdpUvinqw4C4ViShg?pwd=v3h9)（提取码 `v3h9`） |
| 成品 SHA256 | Release 包：<br>linux-x64 `3894fdd8a3a3b0886f557344f1c6de0aad05ec6c8ae7069ac0cd65e783f2eed9`<br>win-x64 `883ed738f17afef7246aea8c346b8224687039dca99dc2871dcf8a3b46af25c6`<br>网盘单机全量包：待补 |
| 部署教程 | [TUTORIAL.md](TUTORIAL.md) |
| 已知问题 | [BUGS.md](BUGS.md)（实时台账在 [上游 Issues](https://github.com/Gloria-GK-406/DNF-Server-86-Version/issues)） |
| 更新日志 | [CHANGELOG.md](CHANGELOG.md) |
| 清单 | [manifest.json](manifest.json) |

## 这个版本现在能做什么

服务端在上游仓库独立开发、发版，本页只做索引，不搬运代码与发布包。网盘提供服务端与 0.4.3 单机全量包，组成与用法以网盘内说明为准。当前已实现：

| 方向 | 内容 |
| --- | --- |
| 角色成长 | 创建与删除角色、经验与升级、技能、转职与觉醒、外观与装扮、称号与成就 |
| 地下城 | 普通地下城与难度、疲劳值、死亡与复活币、虚弱，深渊、各类塔与异界等特殊副本 |
| 掉落与奖励 | 怪物掉落、通关翻牌、袖珍罐、礼包与魔盒 |
| 物品与背包 | 背包、仓库与账号金库、强化与增幅、分解、合成、副职业制作 |
| 商店与交易 | 点券商城、NPC 商店、秘密商店、面交与个人商店、拍卖行与金币寄售 |
| 契约与会员 | 黑钻会员与霸王、达人、成长、晶之、遗忘、魔王等契约 |
| 社交 | 组队与匹配、聊天与广播、好友、公会、结婚与婚房 |
| 其他 | 任务、邮箱、宠物、决斗场；GM 网页后台托管的限时活动数十个 |

各系统完成程度见上游 [业务领域注册表](https://github.com/Gloria-GK-406/DNF-Server-86-Version/blob/main/knowledge/domains/index.md)。

## 还差什么

- 网盘单机全量包的 SHA256 待补。
- 客户端补丁与登录器的源码暂未公开。
- 未实现或未完成的玩法以上游 Issues 与业务领域注册表为准。

## 最短跑通路径

1. 想直接体验：下载网盘里的 0.4.3 单机全量包，按包内说明运行
2. 自己部署服务端：从上游 Releases 下载对应平台的压缩包并核对 SHA256（见上表），再按 [TUTORIAL.md](TUTORIAL.md) 放置 `Script.pvf` 并开启所需服务
3. 启动后按教程第 5 节验证

## 备注

- 基线：从零编写的服务端，不基于任何旧服务端改造；协议与玩法结论连同逆向证据整理在上游 `protocol/` 与 `knowledge/`。
- 开源协议：上游为 AGPL-3.0-only。修改或用它对外架设服务，须按协议向用户提供完整源代码。
- 反馈渠道：服务端问题优先提到上游 Issues；本仓库只记录与本页、教程相关的问题。
- 已知风险：版本升级前须停服并运行包内数据库迁移工具（会先自动备份），不要跳过。
