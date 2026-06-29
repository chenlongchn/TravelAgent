# TravelAgent

基于 Anthropic Claude + MCP 的本地旅游规划 CLI Agent。

## 功能

通过 MCP 协议调用 5 个独立工具,帮用户做多步旅行规划:

- **天气**(真实 Open-Meteo API)
- **火车票**(mock 数据,可替换为真实 API)
- **机票**(mock)
- **酒店**(mock)
- **价格分析**(综合对比)

主程序 `main.py` 是 Anthropic + MCPOrchestrator 的组合入口;每个工具是独立的 MCP server,放在 `servers/<name>/`。

## 启动

```bash
cd d:/pythonCode/TravelAgent
python -m venv .venv `创建虚拟环境`
source .venv/Scripts/activate   # Windows Git Bash
pip install -r requirements.txt
cp .env.example .env
# 编辑 .env,填入 ANTHROPIC_API_KEY
python main.py
```

## REPL 命令

```
>>> 帮我看下东京这周末天气
[agent 调 get_weather,返回真实预报]

>>> 上海到东京的机票和酒店,5 天,预算 5000
[agent 并发调 search_flight + search_hotel + compare_prices]

>>> /tools        # 列出当前可用工具
>>> /clear        # 清空对话
>>> /quit         # 退出
```

## 目录结构

```
main.py                       # 入口
mcp_config.json               # 5 个 MCP server 的注册表
agent/                        # 主程序
  orchestrator.py             # 子进程生命周期 + 工具路由
  client.py                   # Anthropic tool_use 循环
  tools.py                    # MCP tool schema → Anthropic schema
  cli.py                      # REPL
servers/                      # 5 个 MCP server(可独立运行/部署)
  weather/                    # 真实 API
  train_ticket/               # mock
  flight/                     # mock
  hotel/                      # mock
  price_analysis/             # mock 逻辑
```

## 添加新工具

1. 在 `servers/<name>/` 下新建 `server.py` 和 `__init__.py`
2. 在 `mcp_config.json` 加一段 server 配置
3. 重启 `main.py` — 模型自动发现新工具,**不用改 `main.py`**

## 替换 mock 为真实 API

每个 mock server 都是一个简单的纯函数(见 `servers/<name>/server.py`),用对应的真实 HTTP API 替换函数体即可。模型完全不在乎数据真假,只看 tool schema 和返回结构。

## 测试

```bash
pytest -q
```
