# 修复单与补丁包

存放规则见 [docs/04-修复单与补丁规范.md](../docs/04-修复单与补丁规范.md)。

## 放哪

- 版本专属：`patches/v<版本号>/<修复单号>/`（在对应 `version/<版本号>` 分支提交）
- 跨版本通用：`patches/common/<修复单号>/`（在 `main` 提交）

## 修复单号

`v<版本号>-<YYYYMMDD>-<两位序号>`（通用：`common-<YYYYMMDD>-<两位序号>`）

示例：`patches/v110/v110-20261215-01/`

## 每个修复单目录至少包含

- `README.md`：按 [_TEMPLATE/README.md](_TEMPLATE/README.md)
- `manifest.json`：按 [_TEMPLATE/manifest.json](_TEMPLATE/manifest.json)
- 相关的小文件：脚本、diff、配置样例（不要放端 / PVF / 压缩包 / 密钥）

## 流程

1. 复制 `_TEMPLATE` 到 `patches/.../<修复单号>/`；
2. 填好，自测；
3. 提 PR 到对应版本分支或 `main`；
4. 关联 Issue；合并后更新版本 `BUGS.md`、`CHANGELOG.md`。
