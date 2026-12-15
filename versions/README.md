# versions/ 说明

每个目标版本一个目录（`v50` … `v110`），作为该版本的入口页。

## 状态与分支

每个版本同时对应一条 `version/<版本号>` 分支。版本专属内容（版本页、教程、BUGS、CHANGELOG、manifest、补丁、测试记录）在对应分支维护；`main` 上保留占位入口和总表 [VERSIONS.md](../VERSIONS.md)。

## 维护人第一次接手

在 `version/<版本号>` 分支，把 `versions/_TEMPLATE/` 里的五个文件复制到 `versions/v<版本号>/`：

- `README.md`：版本主页（状态、维护人、基线、下载、校验值）
- `TUTORIAL.md`：部署教程
- `BUGS.md`：bug 台账
- `CHANGELOG.md`：更新日志
- `manifest.json`：版本/发布清单

然后按模板填好，更新 `VERSIONS.md` 的状态，在群里同步。

## 状态词

`筹备中` → `整理中` → `可运行` → `已发布`；暂停时写明原因。英文对应 `planning` → `ongoing` → `runnable` → `released` / `paused`（用于 manifest.json）。

## 新增版本

确实需要新增版本由核心组决定：新建 `version/<版本号>` 分支、`versions/v<版本号>/README.md`、在 VERSIONS.md 增加一行，并更新 `tools/validate_repo.py` 的 `VERSIONS` 列表。
