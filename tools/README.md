# tools/

公共工具放这里（只放源码 / 脚本与说明，不放二进制和端）。

## validate_repo.py

校验仓库规则，不依赖第三方库：

```bash
python tools/validate_repo.py
```

CI 在 push 到 `main` / `version/*` 以及任意 PR 时自动跑。检查项：

- 必需文件与版本目录是否齐全；
- 是否混入禁止入库的文件类型（端 / PVF / 压缩包 / 密钥等）；
- 单个文件是否超过 5MB；
- JSON 是否能解析、`manifest.json` 是否缺必填字段；
- 文本中是否疑似 GitHub Token / 私钥 / `.env` 文件。

未来可放：部署脚本、PVF 补丁工具、发布检查助手等。
