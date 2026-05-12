# Telegram Bot (Python)

这是一个最小可运行的 Telegram 机器人，满足以下功能：

- 从环境变量 `TELEGRAM_BOT_TOKEN` 读取机器人 Token
- 用户发送 `/start` 时，回复：`你好，我是你的机器人`
- 用户发送普通文字时，回复：`收到：用户输入的内容`

## 文件说明

- `bot.py`：机器人主程序
- `requirements.txt`：Python 依赖

## 在 Codespaces 里运行

### 1) 打开终端并安装依赖

```bash
pip install -r requirements.txt
```

### 2) 设置环境变量

将你的 Telegram Bot Token 设置到环境变量：

```bash
export TELEGRAM_BOT_TOKEN="你的_token"
```

> 提示：如果希望每次打开 Codespace 自动生效，可以把这行加入 `~/.bashrc`。

### 3) 启动机器人

```bash
python bot.py
```

看到日志输出后，去 Telegram 给你的机器人发送消息测试：

- 发送 `/start`，会回复：`你好，我是你的机器人`
- 发送任意文字，例如 `hello`，会回复：`收到：hello`

## 常见问题

- 如果报错 `环境变量 TELEGRAM_BOT_TOKEN 未设置`：
  - 请确认你已经执行了 `export TELEGRAM_BOT_TOKEN="你的_token"`
  - 并且在同一个终端会话中运行 `python bot.py`
