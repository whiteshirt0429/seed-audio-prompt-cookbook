# 维护与贡献指南 (Maintenance & Contributing)

本仓库采用 **数据驱动的单一事实源（Single Source of Truth）** 架构，避免手工改多份 Markdown 导致词表、模板、Agent Skill 与在线预览页不一致。

## 目录职责边界

1. `data/lexicon/*.yaml`：**唯一手工维护的原子关键词数据源**。
2. `data/presets.yaml`：**唯一手工维护的即拷即用声学配方包与选词数量法则源**。
3. `data/rules.yaml`：**唯一手工维护的四大要素规范与篇幅建议标准源**。
4. `data/templates/*.yaml`：**预留的分类场景模板数据源**。
5. `README.md`、`i18n/`、`docs/`、`skills/`：**全部由 `scripts/build.py` 自动编译生成**，请勿直接手工修改生成产物。

## 日常更新流程

### 新增关键词、配方或场景模板

```bash
# 1. 编辑 data/ 下的 YAML 数据文件
# 2. 一键重编 README、docs/ 全部分册与 skills/
python3 scripts/build.py

# 3. 运行仓库一致性、Schema 与内部链接检查
python3 scripts/validate_repo.py

# 4. 运行静态提示词检查器自检用例
python3 scripts/lint_prompt.py --self-test
```

## 投稿规范

- 提交的所有示例台词、歌词与剧情描述须为原创示例文本，请勿提交受版权保护的影视剧本、商业歌曲歌词或未授权真人声纹素材。
- 每次提交前及 GitHub Actions PR 检查均会运行 `scripts/validate_repo.py` 校验 YAML Schema、链接完整性与构建产物一致性。
