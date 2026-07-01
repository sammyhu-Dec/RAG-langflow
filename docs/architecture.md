# RAG 架构说明

本项目展示的是一个基于 Langflow 的本地 RAG 文档问答流程。

```mermaid
flowchart LR
    A[示例文档] --> B[File 节点]
    B --> C[Split Text 文本切分]
    C --> D[Ollama Embeddings]
    D --> E[Chroma DB 向量库]

    Q[用户问题] --> QE[Ollama Embeddings]
    QE --> E
    E --> P[Parser 整理检索结果]
    P --> T[Prompt 注入 context]
    Q --> T
    T --> L[Ollama LLM]
    L --> O[Chat Output]
```

核心逻辑：

1. 先运行下半部分 Load Data Flow，把文档切分并写入 Chroma DB。
2. 再打开 Playground 提问。
3. 问题会被转换成向量，到 Chroma DB 中检索相似文本片段。
4. 检索结果作为 context 进入 Prompt。
5. LLM 只根据 context 回答，并尽量给出引用。
