# Agent 配置迁移包

适用于 macOS 和 Linux，使用 Python 3.9 或更高版本。先下载并解压整个仓库，进入包含 restore.py 的目录。

## 恢复 Codex

第一条命令预览文件数。第二条命令校验压缩包并写入缺少的文件。已有文件和符号链接会跳过。已有全局指令时，请对照 [AGENTS.md](AGENTS.md) 手动合并差异。

```sh
python3 restore.py
python3 restore.py --apply
```

默认恢复 94 个技能及相关资源、全局指令、Multica 和 xt-forge 手册。脚本会把 `{{HOME}}` 替换为当前用户主目录。用 `python3 restore.py --extras --apply` 可同时恢复 Cursor 规则和 Gemini 全局指令。Cursor 规则引用的技能与钩子需另行安装。恢复后重新打开客户端。

## 查看项目资料

```sh
python3 restore.py --projects "$HOME/agent-projects" --apply
```

项目包按原目录组织，含 53 个技能条目。请先对照 [文件清单](FILES.md) 和实际项目选择需要的文件。

| 目录 | 重点 |
| --- | --- |
| xinyu | 工作区操作摘要、平台开发约定、ICSOC 工单接口 |
| new_ap | 上游同步流程、平台与 Chatwoot 各自的 Nacos 和 SRE 技能。xinyu 平台可参考同名技能 |
| old_ap | Autobots 导航、开发约定、Vue 异步加载、OpenSpec、代码评审、测试和交接 |

## 迁移后配置

- 检查 HOST_LOCAL、USER_LOCAL、PHONE_LOCAL、service.example.invalid 和 CONFIGURE_LOCALLY。按实际环境替换。将所需的 *.example.json 复制为同名 *.json，重新填写参数。不要直接执行模板中的发布命令。
- 在新机器单独配置钥匙串、SSH、WireGuard、浏览器登录、CLI、TeamPulse 钩子及 MCP 服务。按需安装各客户端插件。
- 本包仅供个人私有备份。排除了 cc-local-ops、客户环境原始清单、发布历史、构建产物和应用源码。保留技能自带的辅助脚本。请勿将补齐的真实环境配置推回本仓库。
