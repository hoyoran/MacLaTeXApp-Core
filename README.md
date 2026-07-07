# MacLaTeXApp-Core
MacLaTeXApp: Open-core interactive frontend demonstration baseline. Features full Gradio UI controls, HCI layout mockup, and fault-tolerant local simulation.
# MacLaTeXApp - 前端开源与交互流演示配置 (Frontend Open-Core Baseline)

本项目是一套基于分布式混合云架构的智能 LaTeX 排版自动化系统。

## 🔒 商业版权与闭源环境说明 (Commercial & Architecture Notice)

为了最大程度保护核心商业资产与私有云端算力，本项目采用 **Open-Core (开放核心)** 模式进行技术成果提交与审阅：

1. **开源范围**：本仓库仅公开基于 Gradio 构建的完整前端控制流与交互层源码（`web_ui.py`），供评微及专家审阅人机交互流（HCI）与系统功能面板设计。
2. **闭源保护**：系统的核心调度中枢（基于 **Google Cloud Vertex AI** 企业级智能体与 ADC 鉴权）、云端弹性微服务（**Cloud Run** 容器集群）以及底层算力单元（**Mac Local Runtime** 本地自愈编译器）涉及私有云资产、敏感物理套接字及硬件秘钥，在此提交阶段做安全隔离，不予公开。

---

## 🚀 如何在本地拉起前端演示

为了方便评委亲身体验前端设计，本仓库已内置 **`Mock Mode`（模拟本地运行模式）**。评委无需配置复杂的 GCP 凭证和本地物理 LaTeX 编译链，即可在本地一键查看 UI 拓扑：

### 1. 安装依赖
```bash
pip install -r requirements.txt