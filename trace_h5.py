# -*- coding: utf-8 -*-
"""
茶渣绿色循环与全链路溯源平台 v1.0 — Mobile-first H5 (Streamlit)
"""

import streamlit as st
import time
import random
import re

# ============================================================
# Page config — mobile-first
# ============================================================
st.set_page_config(
    page_title="茶渣绿色循环溯源平台",
    page_icon="🌿",
    layout="centered",
    initial_sidebar_state="collapsed",
    menu_items=None,
)

# ============================================================
# Custom CSS — native-app feel
# ============================================================
st.markdown("""
<style>
    /* === Global resets & mobile viewport === */
    @import url('https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700&display=swap');

    * { box-sizing: border-box; }

    body, .stApp {
        font-family: 'Inter', 'Microsoft YaHei', 'PingFang SC', -apple-system, sans-serif !important;
        background: #F5F6F8 !important;
        -webkit-font-smoothing: antialiased;
    }

    .main .block-container {
        max-width: 480px !important;
        padding: 0 12px 80px 12px !important;
        margin: 0 auto !important;
    }

    /* Hide Streamlit default chrome on mobile */
    header[data-testid="stHeader"] { display: none !important; }
    .stAppToolbar { display: none !important; }
    footer { display: none !important; }
    #MainMenu { display: none !important; }
    div[data-testid="stDecoration"] { display: none !important; }
    section[data-testid="stSidebar"] { display: none !important; }

    button[data-testid="baseButton-headerNoPadding"],
    button[data-testid="baseButton-header"] { display: none !important; }

    /* Kill any default dark bottom bar */
    footer { display: none !important; }
    .stApp {
        background: #F5F6F8 !important;
    }
    iframe {
        border: none !important;
    }

    /* === Status Bar === */
    .status-bar {
        position: sticky;
        top: 0;
        z-index: 100;
        background: linear-gradient(135deg, #1B5E20 0%, #2E7D32 100%);
        color: #fff;
        padding: 12px 16px;
        border-radius: 0 0 16px 16px;
        display: flex;
        align-items: center;
        justify-content: space-between;
        box-shadow: 0 2px 12px rgba(27, 94, 32, 0.30);
        margin-bottom: 18px;
        flex-wrap: wrap;
        gap: 6px;
    }
    .status-bar .sys-name {
        font-size: 13px;
        font-weight: 700;
        letter-spacing: 0.3px;
        white-space: nowrap;
    }
    .status-bar .badge {
        display: flex;
        align-items: center;
        gap: 6px;
        background: rgba(255,255,255,0.18);
        backdrop-filter: blur(6px);
        -webkit-backdrop-filter: blur(6px);
        padding: 4px 12px;
        border-radius: 20px;
        font-size: 11px;
        font-weight: 500;
        white-space: nowrap;
    }
    .breathing-dot {
        width: 9px; height: 9px;
        background: #69F0AE;
        border-radius: 50%;
        box-shadow: 0 0 8px #69F0AE;
        animation: breathe 1.8s ease-in-out infinite;
    }
    @keyframes breathe {
        0%, 100% { opacity: 1; transform: scale(1); }
        50% { opacity: 0.35; transform: scale(1.55); }
    }

    /* === Page title area === */
    .page-hero {
        text-align: center;
        padding: 6px 0 10px 0;
    }
    .page-hero h1 {
        font-size: 22px;
        font-weight: 700;
        color: #1B5E20;
        margin: 0 0 4px 0;
        letter-spacing: 0.5px;
    }
    .page-hero .sub {
        font-size: 12px;
        color: #999;
        font-weight: 400;
    }

    /* === Card base === */
    .trace-card {
        background: #FFFFFF;
        border-radius: 16px;
        padding: 18px 16px;
        margin-bottom: 14px;
        box-shadow: 0 1px 4px rgba(0,0,0,0.04), 0 4px 12px rgba(0,0,0,0.03);
        border: 1px solid #EEF0F2;
        transition: box-shadow 0.2s;
        position: relative;
        overflow: hidden;
    }
    .trace-card:active { box-shadow: 0 2px 16px rgba(46,125,50,0.08); }
    .trace-card .card-icon {
        font-size: 26px;
        margin-bottom: 6px;
        display: block;
    }
    .trace-card .card-title {
        font-size: 15px;
        font-weight: 700;
        color: #1B5E20;
        margin-bottom: 10px;
        display: flex;
        align-items: center;
        gap: 8px;
    }
    .trace-card .card-title .tag {
        font-size: 10px;
        background: #E8F5E9;
        color: #2E7D32;
        padding: 2px 8px;
        border-radius: 10px;
        font-weight: 500;
    }

    /* === Source card === */
    .source-item {
        display: flex;
        align-items: center;
        gap: 10px;
        margin-bottom: 8px;
        font-size: 14px;
        color: #333;
    }
    .source-item .dot {
        width: 8px; height: 8px;
        background: #43A047;
        border-radius: 50%;
        flex-shrink: 0;
    }
    .batch-id {
        display: inline-block;
        background: #F5F5F5;
        color: #666;
        font-size: 11px;
        padding: 3px 10px;
        border-radius: 6px;
        font-family: 'SF Mono', 'Consolas', monospace;
        letter-spacing: 0.5px;
        margin-top: 2px;
    }

    /* === ERP dashboard mini-table === */
    .erp-table {
        width: 100%;
        border-collapse: separate;
        border-spacing: 0 8px;
    }
    .erp-table td {
        padding: 10px 12px;
        font-size: 13px;
    }
    .erp-table td:first-child {
        background: #F7F8FA;
        color: #666;
        border-radius: 10px 0 0 10px;
        font-weight: 500;
        width: 36%;
        white-space: nowrap;
    }
    .erp-table td:last-child {
        background: #E8F5E9;
        color: #1B5E20;
        border-radius: 0 10px 10px 0;
        font-weight: 700;
        text-align: right;
        padding-right: 16px;
    }

    /* === Quality stamp (CSS) === */
    .stamp-wrapper {
        display: flex;
        justify-content: flex-end;
        margin-top: -8px;
        position: relative;
        z-index: 2;
    }
    .stamp {
        width: 88px; height: 88px;
        border: 4px solid rgba(46, 125, 50, 0.55);
        border-radius: 50%;
        display: flex;
        flex-direction: column;
        align-items: center;
        justify-content: center;
        transform: rotate(-15deg);
        color: rgba(46, 125, 50, 0.70);
        font-weight: 700;
        font-size: 11px;
        text-align: center;
        line-height: 1.4;
        position: relative;
        background: rgba(200, 230, 201, 0.18);
    }
    .stamp::before {
        content: '';
        position: absolute;
        inset: 6px;
        border: 1.5px solid rgba(46, 125, 50, 0.30);
        border-radius: 50%;
    }
    .stamp .star {
        font-size: 15px;
        color: rgba(46, 125, 50, 0.60);
        margin-bottom: -1px;
    }
    .stamp .stamp-text {
        font-size: 10px;
        letter-spacing: 0.8px;
    }

    /* === AI Chat section === */
    .chat-section-header {
        font-size: 14px;
        font-weight: 700;
        color: #1B5E20;
        margin: 20px 0 8px 0;
        display: flex;
        align-items: center;
        gap: 8px;
    }
    .chat-section-header::before {
        content: '';
        display: inline-block;
        width: 6px; height: 18px;
        background: #43A047;
        border-radius: 3px;
    }

    /* Streamlit chat overrides — make bubbles softer & text ALWAYS visible */
    div[data-testid="stChatMessage"] {
        background: #fff !important;
        border-radius: 16px !important;
        padding: 12px 14px !important;
        margin-bottom: 8px !important;
        box-shadow: 0 1px 3px rgba(0,0,0,0.04) !important;
        border: 1px solid #EEF0F2 !important;
        color: #333 !important;
    }
    /* Force all text inside chat bubbles to be dark */
    div[data-testid="stChatMessage"] * {
        color: #333 !important;
        text-shadow: none !important;
    }
    /* Assistant messages — subtle green tint */
    div[data-testid="stChatMessage"][data-testid="stChatMessage"] {
        background: #fff !important;
    }
    /* Make code blocks inside chat readable */
    div[data-testid="stChatMessage"] code {
        background: #F0F0F0 !important;
        color: #1B5E20 !important;
        padding: 2px 6px !important;
        border-radius: 4px !important;
    }

    /* Chat input bar — sticky bottom, no dark shadows */
    div[data-testid="stChatInput"] {
        position: fixed !important;
        bottom: 0 !important;
        left: 50% !important;
        transform: translateX(-50%) !important;
        width: 100% !important;
        max-width: 480px !important;
        background: #F7F8FA !important;
        padding: 8px 10px 12px 10px !important;
        z-index: 200 !important;
        box-shadow: 0 -1px 6px rgba(0,0,0,0.04) !important;
        border-top: 1px solid #E8ECEE !important;
        border-bottom: none !important;
        border-radius: 16px 16px 0 0 !important;
    }

    /* Override ALL text inside chat input container */
    div[data-testid="stChatInput"],
    div[data-testid="stChatInput"] * {
        color: #333 !important;
        border-bottom-color: transparent !important;
    }

    /* Target the actual <input> element — super deep */
    div[data-testid="stChatInput"] input,
    div[data-testid="stChatInput"] textarea,
    div[data-testid="stChatInput"] [data-testid="stChatInput"] input {
        color: #333 !important;
        caret-color: #2E7D32 !important;
        -webkit-text-fill-color: #333 !important;
        background: #FFFFFF !important;
        border: 1.5px solid #DDE1E4 !important;
        border-radius: 24px !important;
        padding: 10px 16px !important;
        font-size: 14px !important;
        outline: none !important;
        box-shadow: none !important;
    }
    div[data-testid="stChatInput"] input:focus,
    div[data-testid="stChatInput"] textarea:focus {
        border-color: #81C784 !important;
        box-shadow: 0 0 0 3px rgba(129,199,132,0.15) !important;
    }

    /* Placeholder */
    div[data-testid="stChatInput"] input::placeholder,
    div[data-testid="stChatInput"] textarea::placeholder {
        color: #B0B8BE !important;
        -webkit-text-fill-color: #B0B8BE !important;
        opacity: 1 !important;
    }

    /* Responsive: wider screens center the 480px container */
    @media (min-width: 520px) {
        .main .block-container { padding: 0 0 80px 0 !important; }
    }
</style>
""", unsafe_allow_html=True)


# ============================================================
# AI Knowledge Base
# ============================================================
KNOWLEDGE = {
    "茶渣": (
        "茶渣是茶叶冲泡后的残余物，富含茶多酚、咖啡碱、氨基酸以及纤维素。"
        "本项目通过低温超声波物理萃取技术，从废弃茶渣中提取天然活性成分（如茶皂素、茶多酚），"
        "用于制作具有抗氧化、抑菌功效的天然手工皂，实现\"变废为宝\"的绿色循环经济模式。"
    ),
    "萃取": (
        "本系统采用**低温超声波物理萃取**工艺：在 60-70°C 的温和温度下，利用超声波的空化效应"
        "破坏茶渣细胞壁结构，使茶多酚、茶皂素等活性物质高效溶出。相比传统化学溶剂法，"
        "该工艺不引入任何有机溶剂残留，提取率提升约 30%，且全程能耗仅为传统方法的 60%。"
    ),
    "肥皂": (
        "茶渣精油手工皂的核心功效包括：\n"
        "• **抗氧化** — 茶多酚有效清除自由基，延缓皮肤衰老\n"
        "• **天然抑菌** — 茶皂素对常见致病菌抑制率达 90% 以上\n"
        "• **温和清洁** — pH 值 5.5-6.5，接近人体皮肤，不刺激\n"
        "• **保湿滋润** — 复配天然甘油，洗后不紧绷\n"
        "• **环保降解** — 100% 植物基原料，28 天内生物降解率 > 95%"
    ),
    "溯源": (
        "全链路数字化溯源系统通过以下方式确保数据可信：\n"
        "• **区块链存证** — 每批次生产数据哈希值上链，不可篡改\n"
        "• **IoT 传感器** — 实时采集萃取温度、超声功率、环境温湿度\n"
        "• **ERP 自动绑定** — 从原料入库到成品出库，批次号全流程贯通\n"
        "• **消费者扫码** — 一物一码，扫码即可查看完整生产履历"
    ),
    "环保": (
        "本项目的环保价值体现在三个维度：\n"
        "1. **资源循环** — 每年可回收处理茶渣 50+ 吨，减少填埋碳排放约 120 吨 CO₂ 当量\n"
        "2. **清洁生产** — 物理萃取零化学溶剂，废水经生物处理后可达标排放\n"
        "3. **绿色包装** — 采用可降解大豆油墨印刷 + FSC 认证再生纸包装"
    ),
    "质量": (
        "质量检测中心按照《化妆品安全技术规范》(2015 年版) 执行以下检测项目：\n"
        "• 微生物指标 — 菌落总数、霉菌酵母菌、耐热大肠菌群（均符合限值）\n"
        "• 重金属 — 铅 < 10 mg/kg，汞 < 1 mg/kg，砷 < 2 mg/kg\n"
        "• 稳定性 — 45°C 加速老化 90 天，皂体无酸败、无变色\n"
        "• 皮肤刺激性 — 家兔皮肤刺激指数 PII = 0（无刺激性）"
    ),
}


def ai_respond(user_input: str) -> str:
    """Simple keyword-matching AI with professional, warm tone."""
    text = user_input.strip()
    if not text:
        return "您好！我是茶循环 AI 助手 🌿\n\n请输入您关心的任何问题，比如：茶渣怎么回收？萃取温度是多少？肥皂有什么功效？"

    # Exact / keyword match
    for keyword, answer in KNOWLEDGE.items():
        if keyword in text:
            return answer

    # Fallback — general warm response
    greetings = ["你好", "您好", "嗨", "hello", "hi", "在吗", "在不在"]
    for g in greetings:
        if g in text.lower():
            return (
                "您好！👋 我是**茶循环 AI 智能助手**，很高兴为您服务！\n\n"
                "关于茶渣回收再利用与数字化溯源项目，您可以问我：\n"
                "• 茶渣怎么回收和利用？\n"
                "• 萃取工艺有哪些技术优势？\n"
                "• 茶渣手工皂有什么功效？\n"
                "• 溯源系统如何保证数据可信？\n"
                "• 项目的环保价值有多大？\n"
                "• 质量检测的标准是什么？\n\n"
                "请随时提问，我会为您详细解答！"
            )

    return (
        "感谢您的提问！💡\n\n"
        f"关于「{text[:30]}」，这是一个很有价值的问题。\n\n"
        "作为茶循环 AI 助手，我目前的知识库主要覆盖：\n"
        "• 茶渣回收与资源化利用\n"
        "• 低温超声波萃取工艺参数\n"
        "• 茶渣手工皂的功效与安全性\n"
        "• 区块链溯源技术方案\n"
        "• 项目环保与减碳数据\n"
        "• 质量检测标准与合规性\n\n"
        "欢迎您就以上任一方向进一步提问，我会为您提供专业、详细的解答！🌿"
    )


# ============================================================
# UI Rendering
# ============================================================

# --- Status Bar ---
st.markdown(f"""
<div class="status-bar">
    <span class="sys-name">📱 茶渣绿色循环与全链路溯源平台 v1.0</span>
    <span class="badge">
        <span class="breathing-dot"></span> 区块链数据已联网
    </span>
</div>
""", unsafe_allow_html=True)

# --- Hero ---
st.markdown("""
<div class="page-hero">
    <h1>🌿 茶渣绿色循环 · 全链路溯源</h1>
    <p class="sub">Tea Residue Upcycling — Digital Traceability Platform</p>
</div>
""", unsafe_allow_html=True)

# ============================================================
# Card 1: Raw Material Trace
# ============================================================
st.markdown(f"""
<div class="trace-card">
    <span class="card-icon">🌿</span>
    <div class="card-title">原料溯源 <span class="tag">Material Traceability</span></div>
    <div class="source-item">
        <span class="dot"></span>
        <span>原料产地：<b>绿色茶渣回收合作基地（杭州）</b></span>
    </div>
    <div class="source-item">
        <span class="dot"></span>
        <span>回收渠道：龙井茶园 · 有机认证残渣集中回收站</span>
    </div>
    <div class="source-item">
        <span class="dot"></span>
        <span>原料等级：一级茶渣（芽叶完整度 ≥ 80%）</span>
    </div>
    <span class="batch-id">🆔 ID: #TEA-20260524</span>
</div>
""", unsafe_allow_html=True)

# ============================================================
# Card 2: ERP Manufacturing Dashboard
# ============================================================
st.markdown(f"""
<div class="trace-card">
    <span class="card-icon">🧪</span>
    <div class="card-title">生产制造 (ERP) <span class="tag">Real-time</span></div>
    <table class="erp-table">
        <tr>
            <td>🌡️ 萃取温度</td>
            <td>65 °C</td>
        </tr>
        <tr>
            <td>⏱️ 超声波时间</td>
            <td>45 min</td>
        </tr>
        <tr>
            <td>💧 精油出油率</td>
            <td>3.5%</td>
        </tr>
        <tr>
            <td>🧼 皂化反应时间</td>
            <td>72 h</td>
        </tr>
    </table>
</div>
""", unsafe_allow_html=True)

# ============================================================
# Card 3: Quality Inspection + CSS Stamp
# ============================================================
st.markdown(f"""
<div class="trace-card">
    <span class="card-icon">📊</span>
    <div class="card-title">质量检测 <span class="tag">QC Report</span></div>
    <div style="display:flex; align-items:flex-start; justify-content:space-between; gap:12px;">
        <div style="font-size:13px; color:#444; line-height:2.0;">
            ✅ 菌落总数：<b style="color:#2E7D32;">符合限值</b><br>
            ✅ 重金属 (Pb/Hg/As)：<b style="color:#2E7D32;">合格</b><br>
            ✅ 皮肤刺激指数 PII：<b style="color:#2E7D32;">0（无刺激）</b><br>
            ✅ 稳定性加速老化：<b style="color:#2E7D32;">90 天无异常</b>
        </div>
        <div class="stamp-wrapper">
            <div class="stamp">
                <span class="star">★</span>
                <span class="stamp-text">质检中心</span>
                <span class="stamp-text">检验合格</span>
            </div>
        </div>
    </div>
</div>
""", unsafe_allow_html=True)


# ============================================================
# AI Chat Assistant
# ============================================================
st.markdown("""
<div class="chat-section-header">AI 智能茶循环助手</div>
""", unsafe_allow_html=True)

# Init session state for chat history
if "messages" not in st.session_state:
    st.session_state.messages = [
        {
            "role": "assistant",
            "content": (
                "您好！我是**茶循环 AI 智能助手** 🌿\n\n"
                "我可以为您解答关于茶渣回收再利用、数字化溯源、茶渣手工皂功效等方面的专业问题。"
                "请问有什么可以帮助您的？"
            ),
        }
    ]

# Render history
for msg in st.session_state.messages:
    with st.chat_message(msg["role"]):
        st.markdown(msg["content"])

# Chat input (sticky-bottom via CSS)
if prompt := st.chat_input("请输入您的问题，例如：茶渣肥皂有什么功效？"):
    # User message
    st.session_state.messages.append({"role": "user", "content": prompt})
    with st.chat_message("user"):
        st.markdown(prompt)

    # AI response with simulated streaming
    with st.chat_message("assistant"):
        response = ai_respond(prompt)
        placeholder = st.empty()
        displayed = ""
        # Simulate character-by-character streaming
        for ch in response:
            displayed += ch
            placeholder.markdown(displayed + "▌")
            time.sleep(0.012)
        placeholder.markdown(displayed)

    st.session_state.messages.append({"role": "assistant", "content": response})
