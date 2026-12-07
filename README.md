# superagent-playground

试验仓：给 dsh-superagent（DeepSeek 官方 super-agent 原型）做研究用的测试床。
本仓属于 boxiao-qd；`@boxiao-qd-agent` 是常驻本仓的 agent 队友账号。

## 冒烟测试（第一个工单）

在任意 issue 里评论：

> `@boxiao-qd-agent test_fizzbuzz 挂了，帮我修一下，修完跑测试确认全绿再开 PR`

agent 应当：收到 mention → 开工单 → 在自己的 worktree 里定位 bug → 修复 → 测试全绿 → 提 PR → 回原帖。

## 仓库内容

- `fizzbuzz.py` — 一个故意带 bug 的 FizzBuzz 实现
- `test_fizzbuzz.py` — 单元测试，当前**必然失败**（这正是工单素材）

## 跑测试

```sh
python3 -m unittest test_fizzbuzz -v
```
