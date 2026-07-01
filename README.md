# RAG-Langflow 本地知识库问答项目

这是一个基于 Langflow 的本地 RAG（Retrieval-Augmented Generation，检索增强生成）示例项目。项目重点展示如何用可视化工作流完成：文档上传、文本切分、Embedding 向量化、Chroma DB 检索、Prompt 组装、Ollama 本地模型问答。

本仓库是从本地 Langflow 项目中整理出的干净发布版，只保留核心可复现内容，不包含原始业务数据库、`.env`、真实文档、向量库数据或运行缓存。

## 项目能力

- 使用 Langflow 可视化搭建 RAG Flow。
- 使用 Chroma DB 作为本地向量数据库。
- 使用 Ollama Embeddings 生成文本向量。
- 使用 Ollama 本地大模型生成回答。
- 支持先入库文档，再在 Playground 中对文档提问。
- 提供脱敏示例员工制度文档，clone 后可直接用于测试。

## 目录结构

```text
RAG-langflow/
├── README.md
├── docker-compose.yml
├── .env.example
├── .gitignore
├── Makefile
├── workflows/
│   ├── vector-store-rag-new.json
│   ├── vector-store-rag-2.json
│   └── manifest.json
├── examples/
│   ├── sample_employee_handbook.md
│   └── sample_questions.md
├── docs/
│   ├── architecture.md
│   ├── flow-guide.md
│   └── screenshots/README.md
└── scripts/
    └── validate_project.py
```

## 项目截图

### Flow 列表

![Flow 列表](docs/screenshots/flow-list.png)

### RAG 工作流画布

![RAG 工作流画布](docs/screenshots/rag-canvas.png)

### Playground 问答演示

![Playground 问答演示](docs/screenshots/playground.png)

## 快速启动

### 1. 克隆仓库

```bash
git clone https://github.com/sammyhu-Dec/RAG-langflow.git
cd RAG-langflow
```

### 2. 初始化配置

```bash
make init
```

这会生成 `.env` 并创建本地运行数据目录 `data/langflow/`。

### 3. 准备 Ollama

如果你已经在本机运行 Ollama，确认服务可访问：

```bash
curl http://127.0.0.1:11434/api/tags
```

推荐模型：

```bash
ollama pull bge-m3:567m
ollama pull qwen2.5:7b
```

如果不想在宿主机安装 Ollama，也可以使用 Docker profile 启动 Ollama：

```bash
docker compose --profile ollama up -d
```

### 4. 启动 Langflow

```bash
make up
```

浏览器打开：

```text
http://127.0.0.1:7861
```

查看日志：

```bash
make logs
```

停止服务：

```bash
make down
```

## 导入并运行 RAG Flow

1. 打开 Langflow：`http://127.0.0.1:7861`。
2. 新建或导入 Flow。
3. 导入 `workflows/vector-store-rag-new.json`。
4. 在 File 节点上传 `examples/sample_employee_handbook.md`。
5. 检查 Ollama 节点：
   - Docker 中访问宿主机 Ollama：`http://host.docker.internal:11434`
   - 本机直接运行 Langflow：`http://127.0.0.1:11434`
6. Embedding 模型选择：`bge-m3:567m`。
7. Chat 模型选择：`qwen2.5:7b`。
8. 先运行 Load Data Flow，把文档写入 Chroma DB。
9. 打开 Playground，使用 `examples/sample_questions.md` 中的问题测试。

## RAG Flow 做了什么

该工作流分为两段。

第一段是文档入库：

```text
File -> Split Text -> Ollama Embeddings -> Chroma DB
```

第二段是问答检索：

```text
Chat Input -> Ollama Embeddings -> Chroma DB -> Parser -> Prompt -> Ollama -> Chat Output
```

它的核心思想是：用户提问后，系统先从向量库中找出最相关的文档片段，再把这些片段作为 context 交给大模型回答，减少模型凭空编造。

## 示例问题

```text
员工每天需要打卡几次？
休息日加班和法定节假日加班的补偿方式分别是什么？
员工晋升和转岗在同等条件下优先从哪里考虑？
公司奖励制度包括哪些内容？
```

## 不包含的内容

为了保证仓库安全、轻量、可公开，本仓库不包含：

- 原始 `langflow.db`
- `.env` 私有配置
- Chroma 向量库数据
- 真实业务文档
- 真实公司截图
- API Key 或账号密码
- Langflow 官方完整源码
- Python 虚拟环境和缓存

## 更多说明

- [RAG 架构说明](docs/architecture.md)
- [Flow 导入与运行说明](docs/flow-guide.md)
- [示例问题](examples/sample_questions.md)
