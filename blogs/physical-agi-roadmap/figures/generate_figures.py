#!/usr/bin/env python3
"""Generate 4 simple, plain-language bilingual SVG figures for the Physical AGI post.

Native width: 740px.
Color semantics:
  - Blue (#1a73e8 / #0b57d0 / #f3f7fe): Verifiable sandbox, aligned Real<->Sim loop, Twin-as-Policy, high-density hardware.
  - Warm Orange (#d96b27 / #b04c10 / #fdf2ea): Bottlenecks (cannot rewind, Sim2Real gap, SFT ceiling, low-density setup).
  - Neutral Greys (#202124..#f8f9fa): Context, baselines, frames.
"""

from __future__ import annotations
import os
import xml.etree.ElementTree as ET

OUT_DIR = os.path.dirname(os.path.abspath(__file__))

FONT_SANS = (
    "'Hanken Grotesk', -apple-system, BlinkMacSystemFont, 'PingFang SC', "
    "'Noto Sans SC', 'Hiragino Sans GB', 'Microsoft YaHei', sans-serif"
)
FONT_MONO = "'JetBrains Mono', ui-monospace, SFMono-Regular, Menlo, monospace"

C_WHITE = "#ffffff"
C_BG_SUB = "#f8f9fa"
C_BG_MUTED = "#f1f3f4"
C_INK = "#202124"
C_INK2 = "#3c4043"
C_INK3 = "#5f6368"
C_INK4 = "#80868b"
C_RULE = "#dadce0"
C_RULE2 = "#e8eaed"

C_BLUE = "#1a73e8"
C_BLUE_DARK = "#0b57d0"
C_BLUE_TINT = "#e8f0fe"
C_BLUE_SOFT = "#f3f7fe"
C_BLUE_BORDER = "#aecbfa"

C_ORANGE = "#d96b27"
C_ORANGE_DARK = "#b04c10"
C_ORANGE_SOFT = "#fdf2ea"
C_ORANGE_BORDER = "#f4c4a1"


def svg_header(w: int, h: int, title: str) -> str:
    return f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" width="{w}" height="{h}" role="img" aria-label="{title}">
  <title>{title}</title>
  <defs>
    <marker id="arr-ink" viewBox="0 0 10 10" refX="8.5" refY="5" markerWidth="6" markerHeight="6" orient="auto-start-reverse">
      <path d="M0 1.5 L9 5 L0 8.5 z" fill="{C_INK}"/>
    </marker>
    <marker id="arr-muted" viewBox="0 0 10 10" refX="8.5" refY="5" markerWidth="6" markerHeight="6" orient="auto-start-reverse">
      <path d="M0 1.5 L9 5 L0 8.5 z" fill="{C_INK4}"/>
    </marker>
    <marker id="arr-blue" viewBox="0 0 10 10" refX="8.5" refY="5" markerWidth="6" markerHeight="6" orient="auto-start-reverse">
      <path d="M0 1.5 L9 5 L0 8.5 z" fill="{C_BLUE}"/>
    </marker>
    <marker id="arr-orange" viewBox="0 0 10 10" refX="8.5" refY="5" markerWidth="6" markerHeight="6" orient="auto-start-reverse">
      <path d="M0 1.5 L9 5 L0 8.5 z" fill="{C_ORANGE}"/>
    </marker>
  </defs>
  <style>
    text {{ font-family: {FONT_SANS}; font-variant-numeric: tabular-nums; }}
    .mono {{ font-family: {FONT_MONO}; }}
  </style>
  <rect width="{w}" height="{h}" fill="{C_WHITE}"/>
'''


def write_svg(name: str, content: str) -> None:
    path = os.path.join(OUT_DIR, name)
    ET.fromstring(content)
    with open(path, "w", encoding="utf-8") as f:
        f.write(content)
    print(f"Wrote {name} ({len(content)} bytes)")


# =============================================================================
# Figure 1: Verifiable Sandbox & Four Core Elements (Digital vs Physical)
# =============================================================================
def build_fig1(lang: str) -> str:
    w, h = 740, 356
    t = {
        "en": {
            "title": "Digital domains scale because a Coding Agent has a verifiable sandbox, while Embodied AI must build Eval, Env, Policy, and Hardware Interface for a world that cannot rewind",
            "p1_tag": "A. DIGITAL DOMAINS (MATH &amp; CODE)  EASY TO VERIFY, FAST TO SOLVE",
            "a_node": "Coding Agent",
            "a_sub": "proposes K candidates",
            "s_box": "Verifiable Sandbox (Env + Eval)",
            "s_fail": "fail → rewind",
            "s_pass": "verified → commit",
            "r_out": "Scales pass@1",
            "r_out2": "via standardized Interface",
            "p2_tag": "B. PHYSICAL WORLD  95% PASS@K CANNOT LIFT PASS@1 WITHOUT A SANDBOX",
            "b_why": "Real world cannot rewind, and learning a pixel verifier is as hard as learning the policy",
            "c1_k": "1 · EVAL",
            "c1_t": "Verify Sim2Real",
            "c1_s": "align Sim &amp; Real (RLPF)",
            "c2_k": "2 · ENV",
            "c2_t": "Real ↔ Sim Loop",
            "c2_s": "build &amp; repair Sim live",
            "c3_k": "3 · POLICY",
            "c3_t": "Twin-as-Policy",
            "c3_s": "parallel sim rollouts",
            "c4_k": "4 · INTERFACE",
            "c4_t": "Body + Environment",
            "c4_s": "high-density sampling",
        },
        "zh": {
            "title": "数字领域之所以快是因为 Coding Agent 拥有可验证的 Sandbox，而具身智能需要围绕不能重来的物理世界重构 Eval、Env、Policy 与硬件 Interface",
            "p1_tag": "A. 数字领域（数学与代码） 越容易 verify，被解决得越快",
            "a_node": "Coding Agent",
            "a_sub": "并行采样 K 条候选",
            "s_box": "可 verify 的 Sandbox（Env + Eval）",
            "s_fail": "失败直接回滚",
            "s_pass": "验证通过后提交",
            "r_out": "稳定拉高 pass@1",
            "r_out2": "依托标准化的 Interface",
            "p2_tag": "B. 物理世界  pass@K 能到 95%，但没有 Sandbox 就没法提振 pass@1",
            "b_why": "现实世界不能重来，而单靠数据训一个 verifier 本身和训 policy 一样难，必须在四个环节同时补齐 Sandbox",
            "c1_k": "1 · EVAL 评估与对齐",
            "c1_t": "验证 Sim2Real",
            "c1_s": "用真实交互对齐 Sim 与 Real",
            "c2_k": "2 · ENV 环境",
            "c2_t": "Real ↔ Sim 闭环",
            "c2_s": "先验建 Sim，反馈修 Sim",
            "c3_k": "3 · POLICY 策略",
            "c3_t": "Twin-as-Policy",
            "c3_s": "并行仿真做 test-time scaling",
            "c4_k": "4 · INTERFACE 硬件接口",
            "c4_t": "本体 + 操作环境",
            "c4_s": "最大化单位空间采样密度",
        },
    }[lang]

    body = []
    # Panel A
    body.append(f'<text x="12" y="22" font-size="11" font-weight="700" letter-spacing="0.05em" fill="{C_BLUE_DARK}">{t["p1_tag"]}</text>')

    body.append(f'<rect x="14" y="54" width="142" height="58" rx="9" fill="{C_BG_SUB}" stroke="{C_INK2}" stroke-width="1.3"/>')
    body.append(f'<text x="85" y="79" text-anchor="middle" font-size="13" font-weight="700" fill="{C_INK}">{t["a_node"]}</text>')
    body.append(f'<text x="85" y="97" text-anchor="middle" font-size="10.5" fill="{C_INK3}">{t["a_sub"]}</text>')

    body.append(f'<rect x="196" y="38" width="340" height="92" rx="10" fill="{C_BLUE_SOFT}" stroke="{C_BLUE}" stroke-width="1.3" stroke-dasharray="5 3"/>')
    body.append(f'<text x="210" y="56" font-size="11" font-weight="700" fill="{C_BLUE_DARK}">{t["s_box"]}</text>')

    # 3 fork lines from Coding Agent (156, 83)
    body.append(f'<path d="M 156 83 C 180 83, 192 70, 224 70 L 372 70" fill="none" stroke="{C_INK4}" stroke-width="1.4"/>')
    body.append(f'<circle cx="376" cy="70" r="3.5" fill="{C_INK4}"/>')
    body.append(f'<text x="386" y="74" font-size="10.8" fill="{C_INK4}">× {t["s_fail"]}</text>')

    body.append(f'<path d="M 156 83 L 536 92" fill="none" stroke="{C_BLUE}" stroke-width="2.4"/>')
    body.append(f'<circle cx="404" cy="89" r="4.5" fill="{C_BLUE}"/>')
    body.append(f'<text x="414" y="84" font-size="11" font-weight="700" fill="{C_BLUE_DARK}">✓ {t["s_pass"]}</text>')

    body.append(f'<path d="M 156 83 C 180 83, 192 114, 224 114 L 352 114" fill="none" stroke="{C_INK4}" stroke-width="1.4"/>')
    body.append(f'<circle cx="356" cy="114" r="3.5" fill="{C_INK4}"/>')
    body.append(f'<text x="366" y="118" font-size="10.8" fill="{C_INK4}">× {t["s_fail"]}</text>')

    body.append(f'<line x1="536" y1="92" x2="578" y2="92" stroke="{C_BLUE}" stroke-width="2.4" marker-end="url(#arr-blue)"/>')
    body.append(f'<text x="590" y="87" font-size="13" font-weight="700" fill="{C_BLUE_DARK}">{t["r_out"]}</text>')
    body.append(f'<text x="590" y="105" font-size="11" fill="{C_INK3}">{t["r_out2"]}</text>')

    # Divider
    body.append(f'<line x1="12" y1="152" x2="728" y2="152" stroke="{C_RULE2}" stroke-width="1"/>')

    # Panel B
    body.append(f'<text x="12" y="178" font-size="11" font-weight="700" letter-spacing="0.05em" fill="{C_ORANGE_DARK}">{t["p2_tag"]}</text>')
    body.append(f'<rect x="12" y="190" width="716" height="32" rx="7" fill="{C_ORANGE_SOFT}" stroke="{C_ORANGE_BORDER}" stroke-width="1"/>')
    body.append(f'<text x="370" y="210" text-anchor="middle" font-size="11.5" font-weight="600" fill="{C_ORANGE_DARK}">{t["b_why"]}</text>')

    # 4 connected cards for Eval -> Env -> Policy -> Interface
    cards = [
        (12, t["c1_k"], t["c1_t"], t["c1_s"]),
        (194, t["c2_k"], t["c2_t"], t["c2_s"]),
        (376, t["c3_k"], t["c3_t"], t["c3_s"]),
        (558, t["c4_k"], t["c4_t"], t["c4_s"]),
    ]
    cw = 170
    for idx, (cx, ck, ct, cs) in enumerate(cards):
        body.append(f'<rect x="{cx}" y="244" width="{cw}" height="92" rx="10" fill="{C_BLUE_SOFT}" stroke="{C_BLUE}" stroke-width="1.4"/>')
        body.append(f'<text x="{cx + cw/2:.1f}" y="268" text-anchor="middle" font-size="10" font-weight="700" letter-spacing="0.04em" fill="{C_BLUE_DARK}">{ck}</text>')
        body.append(f'<text x="{cx + cw/2:.1f}" y="293" text-anchor="middle" font-size="13" font-weight="700" fill="{C_INK}">{ct}</text>')
        body.append(f'<text x="{cx + cw/2:.1f}" y="315" text-anchor="middle" font-size="10.5" fill="{C_INK3}">{cs}</text>')
        if idx < 3:
            ax = cx + cw + 2
            body.append(f'<line x1="{ax}" y1="290" x2="{ax+8}" y2="290" stroke="{C_BLUE}" stroke-width="1.8" marker-end="url(#arr-blue)"/>')

    return svg_header(w, h, t["title"]) + "\n  " + "\n  ".join(body) + "\n</svg>\n"


# =============================================================================
# Figure 2: Eval & Env — One-Way Real2Sim2Real vs Real <-> Sim Loop (RLPF)
# =============================================================================
def build_fig2(lang: str) -> str:
    w, h = 740, 324
    t = {
        "en": {
            "title": "One-way Real2Sim2Real gets stuck because Sim2Real is hard to verify, whereas RLPF aligns Simulation and Real World in a live Real-Sim loop",
            "l_tag": "ONE-WAY REAL2SIM2REAL",
            "l_r1": "Real World",
            "l_a1": "Real2Sim (easy to verify)",
            "l_s": "Static Simulation",
            "l_gap": "Sim2Real (hard to verify)",
            "l_gap2": "weight, CoM, friction, texture",
            "l_r2": "Execution mismatch",
            "r_tag": "RLPF  ALIGNING SIMULATION AND REAL WORLD IN A LOOP",
            "real_node": "Real World",
            "real_sub": "physical interaction",
            "sim_node": "Simulation",
            "sim_sub": "verifiable sandbox",
            "top_lbl": "1. Prior builds Sim, then parallel Sim guides action",
            "bot_lbl": "2. Real interaction reveals weight &amp; friction to repair Sim",
            "foot1": "First, the agent acts through this Real ↔ Sim loop.",
            "foot2": "Second, it learns through this loop and distills it into internal capability.",
        },
        "zh": {
            "title": "单向 Real2Sim2Real 卡在 Sim2Real 难以验证，而物理对齐 RLPF 通过 Real 与 Sim 的实时闭环来同时完成行动与学习",
            "l_tag": "传统单向 Real2Sim2Real",
            "l_r1": "Real World",
            "l_a1": "Real2Sim（容易 verify）",
            "l_s": "静态 Simulation",
            "l_gap": "Sim2Real（很难 verify）",
            "l_gap2": "重量、重心、摩擦与纹理未知",
            "l_r2": "真机执行失配",
            "r_tag": "物理对齐 RLPF  对齐的对象是 Simulation 和 Real World",
            "real_node": "Real World",
            "real_sub": "真实物理交互",
            "sim_node": "Simulation",
            "sim_sub": "可推演的 Sandbox",
            "top_lbl": "1. 靠先验从 Real 构造 Sim，并在 Sim 中推演指导行动",
            "bot_lbl": "2. 和真实世界交互拿到反馈，反过来修正 Sim 的建模",
            "foot1": "首先，Agent 以 Real ↔ Sim 的方式去行动。",
            "foot2": "其次，Agent 以同样的方式去学习，沉淀为内在的能力。",
        },
    }[lang]

    body = []

    # Left panel
    body.append(f'<rect x="10" y="10" width="214" height="304" rx="12" fill="{C_BG_SUB}" stroke="{C_RULE2}" stroke-width="1"/>')
    body.append(f'<text x="117" y="34" text-anchor="middle" font-size="10.5" font-weight="700" letter-spacing="0.04em" fill="{C_INK3}">{t["l_tag"]}</text>')

    body.append(f'<rect x="47" y="50" width="140" height="34" rx="8" fill="{C_WHITE}" stroke="{C_INK2}" stroke-width="1.3"/>')
    body.append(f'<text x="117" y="72" text-anchor="middle" font-size="12.5" font-weight="600" fill="{C_INK}">{t["l_r1"]}</text>')

    body.append(f'<line x1="117" y1="84" x2="117" y2="122" stroke="{C_BLUE}" stroke-width="1.8" marker-end="url(#arr-blue)"/>')
    body.append(f'<rect x="22" y="92" width="190" height="18" rx="5" fill="{C_BG_SUB}"/>')
    body.append(f'<text x="117" y="105" text-anchor="middle" font-size="10.5" font-weight="600" fill="{C_BLUE_DARK}">✓ {t["l_a1"]}</text>')

    body.append(f'<rect x="47" y="126" width="140" height="34" rx="8" fill="{C_BLUE_SOFT}" stroke="{C_BLUE_BORDER}" stroke-width="1.3"/>')
    body.append(f'<text x="117" y="148" text-anchor="middle" font-size="12.5" font-weight="600" fill="{C_BLUE_DARK}">{t["l_s"]}</text>')

    body.append(f'<line x1="117" y1="160" x2="117" y2="254" stroke="{C_ORANGE}" stroke-width="2" stroke-dasharray="4 4" marker-end="url(#arr-orange)"/>')
    body.append(f'<rect x="20" y="180" width="194" height="50" rx="8" fill="{C_ORANGE_SOFT}" stroke="{C_ORANGE_BORDER}" stroke-width="1.2"/>')
    body.append(f'<text x="117" y="201" text-anchor="middle" font-size="11.5" font-weight="700" fill="{C_ORANGE_DARK}">? {t["l_gap"]}</text>')
    body.append(f'<text x="117" y="219" text-anchor="middle" font-size="10.3" fill="{C_INK3}">{t["l_gap2"]}</text>')

    body.append(f'<rect x="47" y="258" width="140" height="38" rx="8" fill="{C_ORANGE_SOFT}" stroke="{C_ORANGE}" stroke-width="1.4"/>')
    body.append(f'<text x="117" y="282" text-anchor="middle" font-size="12.5" font-weight="700" fill="{C_ORANGE_DARK}">{t["l_r2"]}</text>')

    # Right panel: clean Real <-> Sim Loop
    body.append(f'<rect x="240" y="10" width="490" height="304" rx="12" fill="{C_WHITE}" stroke="{C_BLUE}" stroke-width="1.4"/>')
    body.append(f'<text x="485" y="34" text-anchor="middle" font-size="10.5" font-weight="700" letter-spacing="0.04em" fill="{C_BLUE_DARK}">{t["r_tag"]}</text>')

    # Simulation node (left) & Real World node (right)
    body.append(f'<rect x="268" y="112" width="156" height="64" rx="11" fill="{C_BLUE_TINT}" stroke="{C_BLUE}" stroke-width="1.8"/>')
    body.append(f'<text x="346" y="139" text-anchor="middle" font-size="14.5" font-weight="700" fill="{C_BLUE_DARK}">{t["sim_node"]}</text>')
    body.append(f'<text x="346" y="159" text-anchor="middle" font-size="11.2" fill="{C_INK3}">{t["sim_sub"]}</text>')

    body.append(f'<rect x="546" y="112" width="156" height="64" rx="11" fill="{C_BG_SUB}" stroke="{C_INK}" stroke-width="1.8"/>')
    body.append(f'<text x="624" y="139" text-anchor="middle" font-size="14.5" font-weight="700" fill="{C_INK}">{t["real_node"]}</text>')
    body.append(f'<text x="624" y="159" text-anchor="middle" font-size="11.2" fill="{C_INK3}">{t["real_sub"]}</text>')

    # Upper arc: Sim -> Real
    body.append(f'<path d="M 368 112 C 398 62, 572 62, 602 108" fill="none" stroke="{C_BLUE}" stroke-width="2.5" marker-end="url(#arr-blue)"/>')
    body.append(f'<rect x="334" y="58" width="302" height="24" rx="7" fill="{C_WHITE}"/>')
    body.append(f'<text x="485" y="74" text-anchor="middle" font-size="11.3" font-weight="700" fill="{C_BLUE_DARK}">{t["top_lbl"]}</text>')

    # Lower arc: Real -> Sim
    body.append(f'<path d="M 602 176 C 572 228, 398 228, 368 180" fill="none" stroke="{C_ORANGE}" stroke-width="2.5" marker-end="url(#arr-orange)"/>')
    body.append(f'<rect x="314" y="202" width="342" height="26" rx="8" fill="{C_ORANGE_SOFT}" stroke="{C_ORANGE_BORDER}" stroke-width="1.1"/>')
    body.append(f'<text x="485" y="219" text-anchor="middle" font-size="11.2" font-weight="700" fill="{C_ORANGE_DARK}">{t["bot_lbl"]}</text>')

    body.append(f'<line x1="276" y1="250" x2="694" y2="250" stroke="{C_RULE2}" stroke-width="1"/>')
    body.append(f'<text x="485" y="273" text-anchor="middle" font-size="11.8" font-weight="600" fill="{C_INK}">{t["foot1"]}</text>')
    body.append(f'<text x="485" y="293" text-anchor="middle" font-size="11.5" fill="{C_INK3}">{t["foot2"]}</text>')

    return svg_header(w, h, t["title"]) + "\n  " + "\n  ".join(body) + "\n</svg>\n"


# =============================================================================
# Figure 3: Policy — Simulation as Scaling Interface (VLA vs CaP/RUA vs TaP)
# =============================================================================
def build_fig3(lang: str) -> str:
    w, h = 740, 412
    t = {
        "en": {
            "title": "Comparison of VLA, CaP/RUA, and Twin-as-Policy, plus measured test-time scaling from K=1 to Robust K=32 across 120 seeds",
            "col1": "PARADIGM",
            "col2": "INPUT",
            "col3": "WHAT IT BUILDS",
            "col4": "TEST-TIME SCALING",
            "col5": "KEY LIMIT OR GAIN",
            "r1_name": "VLA",
            "r1_sub": "Train small policy",
            "r1_in": "Large teleop dataset",
            "r1_enc": "Small policy weights",
            "r1_exec": "Cannot rewind real world",
            "r1_out1": "Needs training",
            "r1_out2": "hard to scale at test time",
            "r2_name": "CaP / RUA",
            "r2_sub": "Code as experience",
            "r2_in": "Coding Agent prior",
            "r2_enc": "Action code / REPL",
            "r2_exec": "Online trial on real arm",
            "r2_out1": "Breaks as env shifts",
            "r2_out2": "101–340 s, 20–40% hits",
            "r3_name": "Twin-as-Policy",
            "r3_sub": "Models environment",
            "r3_in": "Prior + 12 demos",
            "r3_enc": "Local physics Sim",
            "r3_exec": "Parallel Sim rollouts",
            "r3_out1": "No training needed",
            "r3_out2": "1.30 s, $0, 0% hits",
            "chart_title": "SIMULATION AS SCALING INTERFACE  TWIN-AS-POLICY TEST-TIME SCALING ON 120 HARD-CONTACT SEEDS",
            "p_k1": "Open-loop K=1",
            "p_k4": "Twin K=4",
            "p_k16": "Twin K=16",
            "p_k32": "Twin K=32",
            "p_rk32": "Robust K=32",
            "badge_bad": "45% wall hit",
            "badge_good": "0.0% wall hit across K=4..32",
        },
        "zh": {
            "title": "VLA、CaP/RUA 与 Twin-as-Policy 的对比，以及 120 种子上并行仿真的 test-time scaling 实测曲线",
            "col1": "范式",
            "col2": "依赖输入",
            "col3": "核心构建对象",
            "col4": "Test-time Scaling",
            "col5": "本质局限或优势",
            "r1_name": "VLA",
            "r1_sub": "数据训小 Policy",
            "r1_in": "大规模遥操数据",
            "r1_enc": "小模型策略权重",
            "r1_exec": "真机不能重来，难扩展",
            "r1_out1": "依赖重训模型",
            "r1_out2": "难以兑现高 pass@K",
            "r2_name": "CaP / RUA",
            "r2_sub": "写操作经验代码",
            "r2_in": "Coding Agent 先验",
            "r2_enc": "操作代码与脚本",
            "r2_exec": "真机在线多轮试错",
            "r2_out1": "环境一变经验就失效",
            "r2_out2": "101–340 s，20–40% 撞墙",
            "r3_name": "Twin-as-Policy",
            "r3_sub": "建模环境本身",
            "r3_in": "强先验 + 12 条示教",
            "r3_enc": "本地可执行 Sim",
            "r3_exec": "并行 Simulation 推演",
            "r3_out1": "无需训练，直通算力扩展",
            "r3_out2": "1.30 s，$0，0% 撞墙",
            "chart_title": "Simulation 是从 Data 到 Computation 的接口  高难接触与障碍套件 120 种子实测算力扩展",
            "p_k1": "开环 K=1",
            "p_k4": "并行 K=4",
            "p_k16": "并行 K=16",
            "p_k32": "并行 K=32",
            "p_rk32": "鲁棒 K=32",
            "badge_bad": "45% 撞墙急停",
            "badge_good": "K=4 至 32 全程 0.0% 撞墙",
        },
    }[lang]

    body = []
    headers = [
        (18, t["col1"]),
        (134, t["col2"]),
        (284, t["col3"]),
        (434, t["col4"]),
        (586, t["col5"]),
    ]
    for x, lbl in headers:
        body.append(f'<text x="{x}" y="20" font-size="10.5" font-weight="700" letter-spacing="0.05em" fill="{C_INK4}">{lbl}</text>')
    body.append(f'<line x1="10" y1="28" x2="730" y2="28" stroke="{C_RULE}" stroke-width="1"/>')

    def draw_row(y: int, name: str, sub: str, c_in: str, c_enc: str, c_exec: str, out1: str, out2: str, highlight: bool) -> None:
        if highlight:
            body.append(f'<rect x="10" y="{y-10}" width="720" height="62" rx="10" fill="{C_BLUE_SOFT}" stroke="{C_BLUE_BORDER}" stroke-width="1.2"/>')
            body.append(f'<rect x="10" y="{y-10}" width="4" height="62" rx="2" fill="{C_BLUE}"/>')
        else:
            body.append(f'<line x1="10" y1="{y+52}" x2="730" y2="{y+52}" stroke="{C_RULE2}" stroke-width="1"/>')

        name_col = C_BLUE_DARK if highlight else C_INK
        body.append(f'<text x="20" y="{y+17}" font-size="13" font-weight="700" fill="{name_col}">{name}</text>')
        body.append(f'<text x="20" y="{y+34}" font-size="10.8" fill="{C_INK3}">{sub}</text>')

        pill_fill = C_WHITE if highlight else C_BG_SUB
        pill_stroke = C_BLUE_BORDER if highlight else C_RULE
        body.append(f'<rect x="132" y="{y+5}" width="130" height="32" rx="7" fill="{pill_fill}" stroke="{pill_stroke}" stroke-width="1"/>')
        body.append(f'<text x="197" y="{y+25}" text-anchor="middle" font-size="10.8" fill="{C_INK2}">{c_in}</text>')
        body.append(f'<line x1="264" y1="{y+21}" x2="277" y2="{y+21}" stroke="{C_BLUE if highlight else C_INK4}" stroke-width="1.5" marker-end="url(#{"arr-blue" if highlight else "arr-muted"})"/>')

        enc_fill = C_BLUE_TINT if highlight else C_BG_SUB
        enc_stroke = C_BLUE if highlight else C_RULE
        enc_txt = C_BLUE_DARK if highlight else C_INK2
        body.append(f'<rect x="282" y="{y+5}" width="130" height="32" rx="7" fill="{enc_fill}" stroke="{enc_stroke}" stroke-width="{"1.4" if highlight else "1"}"/>')
        body.append(f'<text x="347" y="{y+25}" text-anchor="middle" font-size="10.8" font-weight="{"700" if highlight else "500"}" fill="{enc_txt}">{c_enc}</text>')
        body.append(f'<line x1="414" y1="{y+21}" x2="427" y2="{y+21}" stroke="{C_BLUE if highlight else C_INK4}" stroke-width="1.5" marker-end="url(#{"arr-blue" if highlight else "arr-muted"})"/>')

        body.append(f'<rect x="432" y="{y+5}" width="134" height="32" rx="7" fill="{pill_fill}" stroke="{pill_stroke}" stroke-width="1"/>')
        body.append(f'<text x="499" y="{y+25}" text-anchor="middle" font-size="10.6" fill="{C_INK2}">{c_exec}</text>')
        body.append(f'<line x1="568" y1="{y+21}" x2="581" y2="{y+21}" stroke="{C_BLUE if highlight else C_ORANGE}" stroke-width="1.5" marker-end="url(#{"arr-blue" if highlight else "arr-orange"})"/>')

        o_col = C_BLUE_DARK if highlight else C_ORANGE_DARK
        body.append(f'<text x="586" y="{y+18}" font-size="11.5" font-weight="700" fill="{o_col}">{out1}</text>')
        body.append(f'<text x="586" y="{y+35}" font-size="10.6" fill="{C_INK3}">{out2}</text>')

    draw_row(40, t["r1_name"], t["r1_sub"], t["r1_in"], t["r1_enc"], t["r1_exec"], t["r1_out1"], t["r1_out2"], False)
    draw_row(102, t["r2_name"], t["r2_sub"], t["r2_in"], t["r2_enc"], t["r2_exec"], t["r2_out1"], t["r2_out2"], False)
    draw_row(172, t["r3_name"], t["r3_sub"], t["r3_in"], t["r3_enc"], t["r3_exec"], t["r3_out1"], t["r3_out2"], True)

    body.append(f'<line x1="10" y1="244" x2="730" y2="244" stroke="{C_RULE2}" stroke-width="1"/>')
    body.append(f'<text x="14" y="266" font-size="10.8" font-weight="700" letter-spacing="0.04em" fill="{C_INK3}">{t["chart_title"]}</text>')

    pts = [
        (106, 71.7, t["p_k1"], False),
        (244, 76.7, t["p_k4"], True),
        (382, 81.7, t["p_k16"], True),
        (520, 82.5, t["p_k32"], True),
        (658, 85.8, t["p_rk32"], True),
    ]

    def y_map(val: float) -> float:
        return 372.0 - (val - 65.0) / 25.0 * 88.0

    for g in (70, 80, 90):
        gy = y_map(g)
        body.append(f'<line x1="68" y1="{gy:.1f}" x2="710" y2="{gy:.1f}" stroke="{C_RULE2}" stroke-width="1"/>')
        body.append(f'<text x="60" y="{gy+3.5:.1f}" text-anchor="end" font-size="10.5" fill="{C_INK4}">{g}%</text>')

    path_d = " ".join(f'{"M" if i == 0 else "L"} {x} {y_map(v):.1f}' for i, (x, v, _, _) in enumerate(pts))
    body.append(f'<path d="{path_d}" fill="none" stroke="{C_BLUE}" stroke-width="2.4"/>')

    for x, v, lbl, safe in pts:
        py = y_map(v)
        fill = C_BLUE if safe else C_ORANGE
        body.append(f'<circle cx="{x}" cy="{py:.1f}" r="5.5" fill="{fill}" stroke="{C_WHITE}" stroke-width="1.8"/>')
        body.append(f'<text x="{x}" y="{py-11:.1f}" text-anchor="middle" font-size="11.5" font-weight="700" fill="{C_BLUE_DARK if safe else C_ORANGE_DARK}">{v:.1f}%</text>')
        body.append(f'<text x="{x}" y="394" text-anchor="middle" font-size="11" fill="{C_INK2}">{lbl}</text>')

    body.append(f'<rect x="64" y="357" width="84" height="19" rx="9.5" fill="{C_ORANGE_SOFT}" stroke="{C_ORANGE_BORDER}" stroke-width="1"/>')
    body.append(f'<text x="106" y="370" text-anchor="middle" font-size="10" font-weight="600" fill="{C_ORANGE_DARK}">{t["badge_bad"]}</text>')

    body.append(f'<rect x="448" y="346" width="218" height="21" rx="10.5" fill="{C_BLUE_TINT}" stroke="{C_BLUE_BORDER}" stroke-width="1"/>')
    body.append(f'<text x="557" y="360" text-anchor="middle" font-size="10.5" font-weight="600" fill="{C_BLUE_DARK}">{t["badge_good"]}</text>')

    return svg_header(w, h, t["title"]) + "\n  " + "\n  ".join(body) + "\n</svg>\n"


# =============================================================================
# Figure 4: Sampling & Hardware Interface (SFT ⊂ RL -> Body + Environment)
# =============================================================================
def build_fig4(lang: str) -> str:
    w, h = 740, 364
    t = {
        "en": {
            "title": "SFT provides a human-prior starting point while RL sets the ceiling, making high-density body-and-environment hardware the key to sandbox sampling efficiency",
            "l_tag": "A. SAMPLING VIEW  SFT IS A SUBSET OF RL",
            "l_sft": "SFT (Teleop data)",
            "l_sft_s": "human-prior sampling → good start for Sim",
            "l_rl": "RL (Real-world feedback)",
            "l_rl_s": "outcome-guided sampling → repairs Sim &amp; sets ceiling",
            "l_bottleneck": "Bottleneck shifts to sandbox sampling efficiency",
            "r_tag": "B. HARDWARE = BODY + ENVIRONMENT",
            "r_hub": "Multi-arm hub",
            "r_tier1": "Circular bench",
            "r_tier2": "Multi-tier shelves",
            "r_cam": "Standardized cameras &amp; force sensors",
            "r_bus": "Clean Software / Harness Interface",
            "r_m1": "Maximize sampling density per unit space",
            "r_m2": "Standardize &amp; scale Sim2Real",
        },
        "zh": {
            "title": "SFT 是带着人类先验的采样起点，RL 是结果导向的采样上限，因此硬件必须结合本体与环境来最大化单位空间的采样密度",
            "l_tag": "A. 采样视角  SFT 是 RL 的子集",
            "l_sft": "SFT（遥操与交互数据）",
            "l_sft_s": "带人类先验的采样 → 充当 Simulation 的好起点",
            "l_rl": "RL（与真实世界对齐）",
            "l_rl_s": "结果导向的采样 → 真机反馈修复建模，决定上限",
            "l_bottleneck": "最终卡点落回物理 Sandbox 的真实采样效率",
            "r_tag": "B. 硬件 = 本体 + 环境（标准化与规模化）",
            "r_hub": "三头六臂多臂构型",
            "r_tier1": "环形操作台",
            "r_tier2": "分层台面",
            "r_cam": "标准化视觉与传感布置",
            "r_bus": "给软件与 Harness 提供统一方便的接口",
            "r_m1": "最大化提高单位空间的采样密度",
            "r_m2": "支撑 Sim2Real 的标准化与规模化",
        },
    }[lang]

    body = []

    # Left panel: SFT subset of RL nested sampling diagram (x=10..336)
    body.append(f'<rect x="10" y="10" width="326" height="344" rx="12" fill="{C_BG_SUB}" stroke="{C_RULE2}" stroke-width="1"/>')
    body.append(f'<text x="173" y="34" text-anchor="middle" font-size="10.5" font-weight="700" letter-spacing="0.04em" fill="{C_INK3}">{t["l_tag"]}</text>')

    # Outer blue RL region
    body.append(f'<rect x="28" y="54" width="290" height="222" rx="14" fill="{C_BLUE_SOFT}" stroke="{C_BLUE}" stroke-width="1.6"/>')
    body.append(f'<text x="173" y="80" text-anchor="middle" font-size="13" font-weight="700" fill="{C_BLUE_DARK}">{t["l_rl"]}</text>')
    body.append(f'<text x="173" y="99" text-anchor="middle" font-size="10.3" fill="{C_INK2}">{t["l_rl_s"]}</text>')

    # Inner orange SFT subset region
    body.append(f'<rect x="54" y="164" width="238" height="92" rx="11" fill="{C_ORANGE_SOFT}" stroke="{C_ORANGE}" stroke-width="1.5" stroke-dasharray="5 3"/>')
    body.append(f'<text x="173" y="196" text-anchor="middle" font-size="12.5" font-weight="700" fill="{C_ORANGE_DARK}">{t["l_sft"]}</text>')
    body.append(f'<text x="173" y="216" text-anchor="middle" font-size="10.2" fill="{C_INK2}">{t["l_sft_s"]}</text>')

    # Upward expansion arrows from SFT start to RL ceiling
    for ax in (116, 173, 230):
        body.append(f'<line x1="{ax}" y1="164" x2="{ax}" y2="118" stroke="{C_BLUE}" stroke-width="2" marker-end="url(#arr-blue)"/>')

    # Bottom bridge pill leading straight to Right panel
    body.append(f'<rect x="26" y="294" width="294" height="40" rx="8" fill="{C_WHITE}" stroke="{C_BLUE_BORDER}" stroke-width="1.2"/>')
    body.append(f'<text x="173" y="318" text-anchor="middle" font-size="10.8" font-weight="700" fill="{C_BLUE_DARK}">{t["l_bottleneck"]}</text>')

    # Right panel: Hardware = Body + Environment (x=352..730)
    body.append(f'<rect x="352" y="10" width="378" height="344" rx="12" fill="{C_WHITE}" stroke="{C_BLUE}" stroke-width="1.5"/>')
    body.append(f'<text x="541" y="34" text-anchor="middle" font-size="10.5" font-weight="700" letter-spacing="0.04em" fill="{C_BLUE_DARK}">{t["r_tag"]}</text>')
    body.append(f'<text x="541" y="54" text-anchor="middle" font-size="10.5" font-weight="600" fill="{C_BLUE_DARK}">{t["r_cam"]}</text>')

    cx, cy = 541, 140
    body.append(f'<circle cx="{cx}" cy="{cy}" r="72" fill="none" stroke="{C_BLUE_BORDER}" stroke-width="1.2" stroke-dasharray="4 3"/>')
    for sx, sy in [(cx - 72, cy), (cx + 72, cy), (cx, cy - 72), (cx, cy + 72)]:
        body.append(f'<rect x="{sx-4}" y="{sy-4}" width="8" height="8" rx="2" fill="{C_BLUE}"/>')

    body.append(f'<circle cx="{cx}" cy="{cy}" r="58" fill="{C_BLUE_SOFT}" stroke="{C_BLUE}" stroke-width="1.5"/>')
    body.append(f'<circle cx="{cx}" cy="{cy}" r="38" fill="{C_WHITE}" stroke="{C_BLUE}" stroke-width="1.3" stroke-dasharray="6 2"/>')

    body.append(f'<text x="454" y="100" text-anchor="end" font-size="10.5" font-weight="600" fill="{C_BLUE_DARK}">{t["r_tier1"]}</text>')
    body.append(f'<line x1="458" y1="98" x2="492" y2="116" stroke="{C_BLUE_BORDER}" stroke-width="1"/>')

    body.append(f'<text x="634" y="108" text-anchor="start" font-size="10.3" font-weight="600" fill="{C_INK2}">{t["r_tier2"]}</text>')
    body.append(f'<line x1="630" y1="105" x2="577" y2="124" stroke="{C_INK4}" stroke-width="1"/>')

    body.append(f'<text x="642" y="198" text-anchor="start" font-size="10.3" font-weight="600" fill="{C_INK2}">{t["r_hub"]}</text>')
    body.append(f'<line x1="638" y1="194" x2="558" y2="152" stroke="{C_INK4}" stroke-width="1" stroke-dasharray="3 2"/>')

    # 6 arms ("三头六臂") radiating cleanly around center hub!
    import math
    for deg in (25, 85, 145, 205, 265, 325):
        rad = math.radians(deg)
        rad_mid = math.radians(deg - 14)
        x0 = cx + 18 * math.cos(rad)
        y0 = cy + 18 * math.sin(rad)
        x1 = cx + 36 * math.cos(rad_mid)
        y1 = cy + 36 * math.sin(rad_mid)
        x2 = cx + 50 * math.cos(rad)
        y2 = cy + 50 * math.sin(rad)
        body.append(f'<polyline points="{x0:.1f},{y0:.1f} {x1:.1f},{y1:.1f} {x2:.1f},{y2:.1f}" fill="none" stroke="{C_INK}" stroke-width="2.4" stroke-linecap="round" stroke-linejoin="round"/>')
        body.append(f'<circle cx="{x1:.1f}" cy="{y1:.1f}" r="2.3" fill="{C_WHITE}" stroke="{C_INK}" stroke-width="1.3"/>')
        body.append(f'<circle cx="{x2:.1f}" cy="{y2:.1f}" r="3.3" fill="{C_BLUE}"/>')

    body.append(f'<circle cx="{cx}" cy="{cy}" r="18" fill="{C_BLUE}" stroke="{C_WHITE}" stroke-width="2"/>')
    body.append(f'<text x="{cx}" y="{cy+3.5}" text-anchor="middle" font-size="8.8" font-weight="700" fill="{C_WHITE}">6×ARM</text>')

    body.append(f'<rect x="370" y="232" width="342" height="28" rx="7" fill="{C_BLUE_DARK}"/>')
    body.append(f'<text x="541" y="250" text-anchor="middle" font-size="11" font-weight="600" fill="{C_WHITE}">{t["r_bus"]}</text>')

    for idx, txt in enumerate([t["r_m1"], t["r_m2"]]):
        my = 270 + idx * 32
        body.append(f'<rect x="370" y="{my}" width="342" height="25" rx="6" fill="{C_BLUE_TINT}" stroke="{C_BLUE_BORDER}" stroke-width="1"/>')
        body.append(f'<text x="541" y="{my+16.5}" text-anchor="middle" font-size="11" font-weight="600" fill="{C_BLUE_DARK}">{txt}</text>')

    return svg_header(w, h, t["title"]) + "\n  " + "\n  ".join(body) + "\n</svg>\n"


def main() -> None:
    builders = [
        ("fig1-sandbox", build_fig1),
        ("fig2-rlpf-loop", build_fig2),
        ("fig3-paradigms", build_fig3),
        ("fig4-sampling-hardware", build_fig4),
    ]
    for stem, fn in builders:
        write_svg(f"{stem}.svg", fn("en"))
        write_svg(f"{stem}.zh.svg", fn("zh"))


if __name__ == "__main__":
    main()
