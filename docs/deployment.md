# 公网部署 / Public deployment

当前方案：Streamlit Community Cloud。此文件是部署配置与操作说明，**不是已上线证明**；正式网址和云端验收结果需在部署成功后记录。

## 部署参数

| 项目 | 值 |
| --- | --- |
| 平台 | https://share.streamlit.io/ |
| GitHub 仓库 | `LiangYonghong-code/medical-literature-agent` |
| 分支 | `main`（须包含本次部署文件及 V1.4 源码） |
| Main file path | `deploy/streamlit_app.py` |
| Python version | `3.14`，不要沿用平台默认的其他版本 |
| 访问权限 | Public，评委无须登录 |

在 Advanced settings → Secrets 中填写以下 TOML，用自己的有效密钥替换占位内容：

```toml
DEEPSEEK_API_KEY = "replace-with-your-real-key"
```

真实密钥只保存在平台 Secrets；不要写入本文件、README、Git 仓库或聊天记录。项目原有 `.env` 不上传。

## 操作步骤

1. 使用自己的 GitHub 账号登录 Streamlit Community Cloud，并完成平台要求的 GitHub 授权。
2. Create app → 使用已有 GitHub 仓库，填写上表参数。
3. 在 Advanced settings 中选择 Python 3.14 并填写 Secrets。
4. 选择可用的 App URL 子域名，然后 Deploy。等待依赖安装和模型准备完成。
5. 确认分享权限为 Public，再使用无登录窗口和另一网络访问正式 `https://…streamlit.app/` 地址。
6. 完成下方云端验收，成功后把正式地址添加到 README 和比赛提交表。

## 如何运行

评委浏览器 → Streamlit 云端应用 → 本地 BGE/FAISS/BM25 检索 → DeepSeek 生成回答。
PMID/DOI 导入由云端应用请求 NCBI。运行不依赖作者电脑开机，也不暴露作者电脑端口。

- `deploy/requirements.txt` 使用与本地验收相同的主要版本，并明确安装 CPU 版 PyTorch。
- 云端入口首次准备 `BAAI/bge-small-en-v1.5`，固定到已验收模型修订 `5c38ec7c405ec4b44b94cc5a9bb96e735b38267a`；不下载 ONNX、GPU 或其他重复权重。
- 完整模型目录通过 `LITERATURE_MODEL_PATH` 交给原服务层。显式传入的模型参数仍优先；原本地入口继续保留默认行为。
- Secrets 只进入服务进程环境。访客不需要输入 API key。
- 个人文献库、答案和笔记仍只存于浏览器对应的服务器会话。服务重启或会话结束可能丢失，需下载阅读卡保存。

## 云端验收清单

- 无登录窗口可打开作品，首页无异常。
- 默认库完成一次真实问答，检查引用来源与证据句。
- DOI/PMID 导入、切换文献库正常。
- Word 和 Markdown 均能下载，内容包含最新笔记。
- 第二个独立会话看不到第一个会话的个人库与笔记。
- 另一设备或网络能访问正式网址。

本地单元测试、HTTP 200 和平台构建成功不能替代上述完整云端验收。

## 费用与维护

Streamlit Community Cloud 当前提供免费托管；DeepSeek API 仍按实际使用收费，NCBI 导入不调用 DeepSeek。公开访客产生的生成请求使用作者的 API 账户。

免费实例有资源限制，也可能闲置休眠，首次唤醒需等待；不承诺全天候立即响应。评审前检查链接并预热一次。多人并发时，应观察内存和生成请求用量，必要时迁移到资源更充足的托管服务。

部署后，向已绑定分支推送代码会触发更新；依赖变化会重新构建。修改密钥使用平台的 App settings → Secrets。重启、更新会清空服务器内存中的会话数据。

## English summary

Deploy `deploy/streamlit_app.py` from the GitHub repository on Streamlit Community Cloud with Python 3.14. Store `DEEPSEEK_API_KEY` in the platform's Secrets settings, select public access, and verify the resulting URL without signing in. The cloud entry installs CPU dependencies and prepares a pinned BGE model before rendering the existing application. The author's computer can be switched off after deployment. Hosting is currently free; DeepSeek usage is charged to the author's API account. Free hosting may sleep and is resource-limited. Personal libraries and notes remain session-only.

## 本地部署预检（2026-12-05）

- 230 项离线测试通过，包括云端入口、密钥来源优先级、不完整模型文件拒绝和模型目录传递。
- `pip check` 无依赖冲突；验收环境补装项目声明的 `python-docx==1.2.0`。
- 真实模型准备与默认库检索通过：使用上述固定模型修订，50 篇文献、58 个片段，机制示例返回 5 篇文献。
- 这些结果为本地预检，不是云端构建或公网问答验收；本轮预检未调用付费生成 API。

## 官方资料

- [部署步骤与 Python 选择](https://docs.streamlit.io/deploy/streamlit-community-cloud/deploy-your-app/deploy)
- [依赖文件识别顺序](https://docs.streamlit.io/deploy/streamlit-community-cloud/deploy-your-app/app-dependencies)
- [Secrets 配置](https://docs.streamlit.io/deploy/streamlit-community-cloud/deploy-your-app/secrets-management)
- [资源限制与运行维护](https://docs.streamlit.io/deploy/streamlit-community-cloud/manage-your-app)
