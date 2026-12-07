# pairwise-scheduler-admin

## 领域

应用开发

## 主题

定时任务后台调度

## 说明

调度按时区、手动按同入口、失败按告警。

## 目录

- `desktop/__init__.py`
- `desktop/scheduler.py`：15 个待实现函数，当前全部抛出 `NotImplementedError`
- `tests/test_scheduler.py`：15 个参数化用例
- `conftest.py`：把仓库根目录加入 `sys.path`

## 运行

```bash
python -m pytest -q
```

初始状态：15 个用例全部失败。
