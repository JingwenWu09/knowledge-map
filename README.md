# knowledge-map

**知识地图**是一款中文 Codex Skill。给它一个词、几条零碎笔记或一个想完成的目标，它会帮你找出已有知识的位置、还缺哪些环节，以及先学什么。

## 使用

把整个仓库克隆到本机的 Skills 目录：

```sh
git clone https://github.com/JingwenWu09/knowledge-map.git ~/.codex/skills/knowledge-map
```

在 Codex 中试试：

> $knowledge-map 我只听说过前端和数据库。能不能从“点一下收藏，刷新后还能看到”开始，帮我理清全栈开发？

默认生成一份可离线打开的 HTML 和一份可编辑的 Markdown。两份都能从头读到尾。网页可从目录跳到某个知识点，沿着关系查看上下文，勾选学习进度，做完题再看答案。打印时会显示全部正文、答案和来源地址。

## 怎么读

先看开头的判断和阅读路线，再跟着一个完整案例理解事情的经过。例如，星标亮了，为什么刷新后找不到刚收藏的文章？页面改了图标，服务器却可能拒绝了保存请求。地图会把两件事分开讲，解释需要什么证据才能确认结果。

最后用新情境检验自己能否独立判断。每道练习都有参考答案或评分要点，拿到纸质版也能完成。

生成器只需要 Python 3 标准库。输入格式见[示例和说明](references/format.md)。需要把其中某段原理做成可播放的流程图或可旋转的模型时，可配合 [knowledge-visualizer](https://github.com/JingwenWu09/knowledge-visualizer)。

我从chatgpt中添加
