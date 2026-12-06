# pairwise-subscribe-message

## 领域

应用开发

## 主题

订阅消息授权

## 说明

申请按一次、开关按真实、模板按版本。

## 目录

- `web/__init__.py`
- `web/submsg.py`：15 个待实现函数，当前全部抛出 `NotImplementedError`
- `tests/test_submsg.py`：15 个参数化用例
- `conftest.py`：把仓库根目录加入 `sys.path`

## 运行

```bash
python -m pytest -q
```

初始状态：15 个用例全部失败。
