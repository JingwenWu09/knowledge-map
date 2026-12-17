# knowledge-map

**知识地图**是一款中文 Codex Skill。给它一个词、几条零碎笔记或一个想完成的目标，它会帮你找出已有知识的位置、还缺哪些环节，以及先学什么。

## 使用

把整个仓库克隆到本机的 Skills 目录：

```sh
git clone https://github.com/JingwenWu09/knowledge-map.git ~/.codex/skills/knowledge-map
```

在 Codex 中试试：

> $knowledge-map 我只听说过前端和数据库。能不能从“点一下收藏，刷新后还能看到”开始，帮我理清全栈开发？

默认会生成两份内容一致的文件：一份可离线打开的 HTML，一份可编辑的 Markdown。网页可点选模块、追踪上下游、勾选自查项，打印时会展开全部模块。

## 输出的四个层次

1. **全局地图**：从哪些概念进入这个领域。
2. **知识清单**：每一块解决什么问题，用什么例子自测。
3. **关联机制**：一处操作为何会影响另一个环节。
4. **行动路径**：现在先做什么，怎样判断已经学会。

生成器只需要 Python 3 标准库。输入格式见[示例和说明](references/format.md)。需要把其中某段原理做成可播放的流程图或可旋转的模型时，可配合 [knowledge-visualizer](https://github.com/JingwenWu09/knowledge-visualizer)。
