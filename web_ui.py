# -*- coding: utf-8 -*-
import os
import gradio as ui

# ==============================================================================
# COPYRIGHT & LICENSE NOTICE (版权声明)
# Copyright (C) 2026 Linran (Xiao Chiyi). All rights reserved.
# 
# 商业闭源声明：本项目核心后端逻辑（包含 Vertex AI 调度、Cloud Run 微服务及 
# Mac LaTeX 编译 Runtime）为商业私有资产。本仓库仅开源前端 UI 交互流。
# ==============================================================================

# 1. 彻底移除真实的 CLOUD_RUN_URL，改用本地 Mock 机制
CLOUD_RUN_URL = os.environ.get("CLOUD_RUN_URL", "https://mock-api.placeholder.local")

def process_latex_commercial_mock(user_input):
    # 模拟一个完美的 LaTeX 输出返回
    mock_response = r"""\documentclass{article}
\usepackage[utf8]{inputenc}
\title{Commercial Demo Version}
\begin{document}
\maketitle
这是商业闭源后端的模拟输出。真正运行需要连接私有 Vertex AI 调度器与 Mac Runtime 物理节点。
\end{document}"""
    return "编译成功 (Mock Mode)", mock_response


with ui.Blocks(title="LaTeX 智能排版自动化系统") as demo:
    ui.Markdown("# 🚀 MacLaTeXApp (Frontend Core)")
    
    with ui.Row():
        txt_input = ui.Textbox(label="输入原始文本/草稿", lines=5)
        btn_submit = ui.Button("开始智能排版")
    
    with ui.Row():
        status_out = ui.Textbox(label="系统状态日志")
        latex_out = ui.Textbox(label="生成的标准 LaTeX 源码", lines=8)
        
    btn_submit.click(
        fn=process_latex_commercial_mock, 
        inputs=[txt_input], 
        outputs=[status_out, latex_out]
    )

if __name__ == "__main__":
    demo.launch()