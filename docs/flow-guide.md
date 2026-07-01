# Flow 导入与运行说明

## 推荐 Flow

优先导入：

- `workflows/vector-store-rag-new.json`

备用 Flow：

- `workflows/vector-store-rag-2.json`

## 导入方式

1. 启动 Langflow。
2. 打开 `http://127.0.0.1:7861`。
3. 点击 `New Flow` 或导入入口。
4. 选择 `workflows/vector-store-rag-new.json`。
5. 进入画布后，检查 Ollama 和 Chroma DB 节点配置。

## 节点配置

Ollama Base URL：

- 如果 Langflow 用 Docker 跑，Ollama 在宿主机跑：`http://host.docker.internal:11434`
- 如果 Langflow 和 Ollama 都在宿主机跑：`http://127.0.0.1:11434`
- 如果 Ollama 在另一台机器：`http://<机器IP>:11434`

Embedding 模型：

- `bge-m3:567m`

Chat 模型：

- `qwen2.5:7b`

Chroma Collection：

- `rag_sample_app_v2`

## 运行顺序

1. 在 File 节点上传 `examples/sample_employee_handbook.md`。
2. 运行 Load Data Flow，将示例文档写入 Chroma DB。
3. 打开 Playground。
4. 输入 `examples/sample_questions.md` 中的问题。
5. 检查回答是否基于文档内容。
