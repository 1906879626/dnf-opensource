# DNF 全版本开源共建（50 → 110）

> 从最早的端一路修到 110 暗影岛：修好一版，放一版。
> 每一版都配齐三样：**能跑的端 · 部署教程 · 修复记录（bug 台账）**。

[![validate-repo](https://github.com/1906879626/dnf-opensource/actions/workflows/validate.yml/badge.svg?branch=main)](https://github.com/1906879626/dnf-opensource/actions/workflows/validate.yml)

[项目说明](docs/00-项目说明.md) · [参与指南](CONTRIBUTING.md) · [版本总表](VERSIONS.md) · [路线图](ROADMAP.md) · [常见问题](docs/FAQ.md)

> 仓库状态：v0.1 模板（2026-12-15 初建）。结构、规范、文案都还可以改，有想法直接提 Issue / PR。

## 做什么

- **覆盖版本**：50 / 55 / 60 / 70 / 75 / 80 / 85 / 86 / 90 / 95 / 100 / 105 / 110。
- **推进方式**：从最早的端起步，一版一版往后修，一路修到 110 暗影岛；修好一版、放一版。
- **当前主线**：110 暗影岛。
- **不碰**：115 国服运营版本，不修、不放。
- **不做**：不收费、不卖端、不卖课；不碰充值、不搞商业服。
- **约定**：贡献者署名、优先体验、测试位优先。

## 仓库里有什么

| 位置 | 内容 |
| --- | --- |
| [VERSIONS.md](VERSIONS.md) | 各版本状态总表（分支、维护人、状态、发布入口） |
| [versions/](versions/README.md) | 每个版本的入口页；模板在 [versions/_TEMPLATE/](versions/_TEMPLATE/README.md) |
| [docs/](docs/README.md) | 项目说明、参与方式、维护人制度、分支规范、补丁规范、发布规范、合规声明 |
| [patches/](patches/README.md) | 修复单与补丁包；模板在 [patches/_TEMPLATE/](patches/_TEMPLATE/README.md) |
| [tools/](tools/README.md) | 公共工具（目前有仓库校验脚本） |
| [.github/](.github/) | Issue 表单、PR 模板、自动校验工作流 |
| [CONTRIBUTORS.md](CONTRIBUTORS.md) | 贡献者名单 |

**本仓库不放**：服务端 / 客户端程序、完整 PVF、客户端资源、压缩包、密钥。成品端走 Release 或网盘，仓库里只留清单、校验值、补丁、工具和教程。边界见 [docs/06-端与PVF不入库约定.md](docs/06-端与PVF不入库约定.md)。

## 分支怎么用（先看这一句）

- `main`：公共层——规范、模板、公共工具、跨版本修复、版本总表。
- `version/<版本号>`（例：`version/110`）：这个版本自己的分支——版本页面、专属补丁、教程、测试记录、发布。
- 通用修复先在 `main` 合，再同步到各版本分支；只影响某个版本的修复，直接提 `version/<版本号>`。
- 详细规则：[docs/03-分支与协作规范.md](docs/03-分支与协作规范.md)。

## 怎么参与

1. **认领一个版本当维护人**：按 [docs/02-版本维护人制度.md](docs/02-版本维护人制度.md) 提「认领版本」Issue，先做一个 [7 天小任务](docs/07-7天小任务.md)，确认后进入 [VERSIONS.md](VERSIONS.md)。
2. **会修 bug / 会改端**：按 [docs/04-修复单与补丁规范.md](docs/04-修复单与补丁规范.md) 提交修复单或 PR。
3. **不会 git**：把「修复单 + 补丁包」按模板整理好发到群里，由维护人代转 Issue / 代合并。
4. **不会技术**：跑图报 bug、整理资料目录、写教程、验证修复，都算贡献。
5. **新手先看**：[CONTRIBUTING.md](CONTRIBUTING.md)。

## 节奏

- 每月 **1 号、15 号** 集中收 PR、同步主干、更新版本总表。
- 版本维护人平时在自己分支推进；修好、验完、发版。
- 发现安全问题 / 误提交了密钥：请立刻私聊发起人，不要先公开 Issue。

## 声明

- DNF 及相关素材版权归原权利方，本项目仅用于技术研究与学习交流，不提供商业运营服务。
- 本仓库开源许可证**待定**，详见 [docs/09-合规与声明.md](docs/09-合规与声明.md)；正式发布前由发起人与核心组确定。
