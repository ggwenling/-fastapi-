# -*- coding: utf-8 -*-
"""Generate Algorithm Design & Analysis exam paper as Word doc with styled graph images."""

from __future__ import annotations

import math
from pathlib import Path

import matplotlib.pyplot as plt
from docx import Document

plt.rcParams["font.sans-serif"] = ["Microsoft YaHei", "SimHei", "Arial Unicode MS", "DejaVu Sans"]
plt.rcParams["axes.unicode_minus"] = False
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.oxml.ns import qn
from docx.shared import Cm, Inches, Pt, RGBColor
from matplotlib.patches import Circle, FancyArrowPatch

OUTPUT_DIR = Path(__file__).resolve().parent
IMG_DIR = OUTPUT_DIR / "images"
DOCX_PATH = OUTPUT_DIR / "算法设计与分析模拟试卷.docx"


def _set_cell_font(cell, text: str, size: int = 10.5):
    cell.text = text
    for paragraph in cell.paragraphs:
        for run in paragraph.runs:
            run.font.size = Pt(size)
            run.font.name = "宋体"
            run._element.rPr.rFonts.set(qn("w:eastAsia"), "宋体")


def _add_para(doc: Document, text: str, bold: bool = False, size: int = 10.5, center: bool = False):
    p = doc.add_paragraph()
    if center:
        p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    run = p.add_run(text)
    run.bold = bold
    run.font.size = Pt(size)
    run.font.name = "宋体"
    run._element.rPr.rFonts.set(qn("w:eastAsia"), "宋体")
    return p


def _add_heading(doc: Document, text: str, level: int = 1):
    h = doc.add_heading(text, level=level)
    for run in h.runs:
        run.font.name = "黑体"
        run._element.rPr.rFonts.set(qn("w:eastAsia"), "黑体")
        run.font.color.rgb = RGBColor(0, 0, 0)
    return h


def _normalize(x: float, y: float, cx: float, cy: float, r: float = 0.05):
    dx, dy = x - cx, y - cy
    dist = math.hypot(dx, dy) or 1.0
    return cx + dx / dist * r, cy + dy / dist * r


def draw_styled_graph(
    filename: str,
    nodes: list[str],
    edges: list[tuple],
    pos: dict[str, tuple[float, float]],
    directed: bool = True,
    warm_nodes: set[str] | None = None,
    title: str | None = None,
):
    """Draw graph in dark glowing style similar to exam reference image."""
    warm_nodes = warm_nodes or set(nodes[: max(1, len(nodes) // 2)])

    fig, ax = plt.subplots(figsize=(8, 6), facecolor="#000000")
    ax.set_facecolor("#000000")
    ax.axis("off")

    if title:
        ax.text(
            0.5,
            1.03,
            title,
            transform=ax.transAxes,
            ha="center",
            va="bottom",
            fontsize=13,
            color="#CCCCCC",
            fontweight="bold",
        )

    # edges: (u, v, weight) or (u, v)
    for edge in edges:
        u, v = edge[0], edge[1]
        weight = edge[2] if len(edge) > 2 else None
        x1, y1 = pos[u]
        x2, y2 = pos[v]
        sx, sy = _normalize(x1, y1, x2, y2, 0.055)
        ex, ey = _normalize(x2, y2, x1, y1, 0.055)

        if directed:
            style = "Simple,tail_width=0.5,head_width=4,head_length=6"
            patch = FancyArrowPatch(
                (sx, sy),
                (ex, ey),
                arrowstyle=style,
                color="#9AA0A6",
                linewidth=1.8,
                mutation_scale=1,
                zorder=2,
            )
        else:
            patch = FancyArrowPatch(
                (sx, sy),
                (ex, ey),
                arrowstyle="-",
                color="#9AA0A6",
                linewidth=1.8,
                zorder=2,
            )
        ax.add_patch(patch)

        if weight is not None:
            mx, my = (x1 + x2) / 2, (y1 + y2) / 2
            ax.text(
                mx,
                my + 0.03,
                str(weight),
                color="#FF6B35",
                fontsize=13,
                fontweight="bold",
                ha="center",
                va="center",
                zorder=6,
            )

    for node in nodes:
        x, y = pos[node]
        warm = node in warm_nodes
        glow = "#FFE680" if warm else "#66CCFF"
        fill = "#FFF8DC" if warm else "#3399FF"

        for radius, alpha in [(0.11, 0.12), (0.085, 0.22), (0.065, 0.45)]:
            ax.add_patch(Circle((x, y), radius, color=glow, alpha=alpha, zorder=3))
        ax.add_patch(
            Circle(
                (x, y),
                0.05,
                facecolor=fill,
                edgecolor="#FFFFFF",
                linewidth=1.6,
                zorder=4,
            )
        )
        ax.text(
            x,
            y,
            node,
            ha="center",
            va="center",
            fontsize=14,
            fontweight="bold",
            color="#111111",
            zorder=5,
        )

    xs = [pos[n][0] for n in nodes]
    ys = [pos[n][1] for n in nodes]
    pad = 0.25
    ax.set_xlim(min(xs) - pad, max(xs) + pad)
    ax.set_ylim(min(ys) - pad, max(ys) + pad)

    out = IMG_DIR / filename
    fig.savefig(out, dpi=180, bbox_inches="tight", facecolor="#000000", pad_inches=0.15)
    plt.close(fig)
    return out


def draw_chessboard(filename: str, queens: list[tuple[int, int]] | None = None):
    """Draw 4x4 chessboard for N-queens question."""
    fig, ax = plt.subplots(figsize=(4.5, 4.5), facecolor="#000000")
    ax.set_facecolor("#000000")
    ax.set_xlim(0, 4)
    ax.set_ylim(0, 4)
    ax.set_aspect("equal")
    ax.axis("off")

    light, dark = "#D4AF78", "#6B4F2A"
    for r in range(4):
        for c in range(4):
            color = light if (r + c) % 2 == 0 else dark
            ax.add_patch(plt.Rectangle((c, 3 - r), 1, 1, facecolor=color, edgecolor="#333333"))

    queens = queens or []
    for r, c in queens:
        x, y = c + 0.5, 3 - r + 0.5
        for radius, alpha in [(0.28, 0.15), (0.22, 0.35)]:
            ax.add_patch(Circle((x, y), radius, color="#FFE680", alpha=alpha))
        ax.add_patch(Circle((x, y), 0.18, facecolor="#FFF8DC", edgecolor="#FFFFFF", linewidth=1.2))
        ax.text(x, y, "Q", ha="center", va="center", fontsize=16, fontweight="bold", color="#111111")

    out = IMG_DIR / filename
    fig.savefig(out, dpi=180, bbox_inches="tight", facecolor="#000000", pad_inches=0.1)
    plt.close(fig)
    return out


def generate_images() -> dict[str, Path]:
    IMG_DIR.mkdir(parents=True, exist_ok=True)
    images: dict[str, Path] = {}

    # 1) Graph coloring (undirected)
    images["coloring"] = draw_styled_graph(
        "graph_coloring.png",
        nodes=["A", "B", "C", "D", "E"],
        edges=[("A", "B"), ("A", "C"), ("B", "C"), ("B", "D"), ("C", "D"), ("D", "E")],
        pos={"A": (0, 1), "B": (1, 1.5), "C": (2, 1), "D": (2.5, 0), "E": (3.5, 0.2)},
        directed=False,
        warm_nodes={"A", "B", "C"},
        title="图着色问题（无向图）",
    )

    # 2) Dijkstra directed graph
    images["dijkstra"] = draw_styled_graph(
        "dijkstra_graph.png",
        nodes=["A", "B", "C", "D", "E"],
        edges=[
            ("A", "B", 4),
            ("A", "C", 2),
            ("B", "C", 5),
            ("B", "D", 10),
            ("C", "D", 3),
            ("C", "E", 8),
            ("D", "E", 2),
        ],
        pos={"A": (0, 1), "B": (1.2, 1.8), "C": (1.5, 0.5), "D": (2.8, 1.2), "E": (3.8, 0.5)},
        directed=True,
        warm_nodes={"A", "B", "C"},
        title="Dijkstra 单源最短路径（有向图，源点 A）",
    )

    # 3) MST undirected graph
    images["mst"] = draw_styled_graph(
        "mst_graph.png",
        nodes=["A", "B", "C", "D", "E", "F"],
        edges=[
            ("A", "B", 4),
            ("A", "C", 8),
            ("B", "C", 11),
            ("B", "D", 8),
            ("C", "D", 7),
            ("C", "E", 2),
            ("D", "E", 9),
            ("D", "F", 14),
            ("E", "F", 10),
        ],
        pos={
            "A": (0, 1.2),
            "B": (1, 2),
            "C": (2, 1.5),
            "D": (2.8, 0.5),
            "E": (3.8, 1.3),
            "F": (4.8, 0.4),
        },
        directed=False,
        warm_nodes={"A", "B", "C"},
        title="最小生成树（无向带权图）",
    )

    # 4) Reference-style directed graph (like user image)
    images["reference"] = draw_styled_graph(
        "reference_graph.png",
        nodes=["a", "b", "c", "d", "e", "f"],
        edges=[
            ("a", "b", 2),
            ("a", "c", 5),
            ("b", "c", 1),
            ("b", "d", 3),
            ("c", "d", 3),
            ("c", "e", 4),
            ("c", "f", 1),
            ("d", "e", 1),
            ("d", "f", 4),
            ("e", "f", 1),
        ],
        pos={
            "a": (0, 1.0),
            "b": (1.2, 1.8),
            "c": (1.5, 0.3),
            "d": (2.8, 1.4),
            "e": (3.5, 0.8),
            "f": (4.5, 0.2),
        },
        directed=True,
        warm_nodes={"a", "b", "c"},
        title="有向带权图示例",
    )

    images["chess_blank"] = draw_chessboard("chessboard_4x4_blank.png")
    images["chess_answer"] = draw_chessboard(
        "chessboard_4x4_answer.png", queens=[(0, 1), (1, 3), (2, 0), (3, 2)]
    )

    return images


def build_document(images: dict[str, Path]) -> Path:
    doc = Document()
    section = doc.sections[0]
    section.top_margin = Cm(2.0)
    section.bottom_margin = Cm(2.0)
    section.left_margin = Cm(2.2)
    section.right_margin = Cm(2.2)

    style = doc.styles["Normal"]
    style.font.name = "宋体"
    style.font.size = Pt(10.5)
    style._element.rPr.rFonts.set(qn("w:eastAsia"), "宋体")

    title = doc.add_paragraph()
    title.alignment = WD_ALIGN_PARAGRAPH.CENTER
    r = title.add_run("算法设计与分析 · 模拟试卷")
    r.bold = True
    r.font.size = Pt(18)
    r.font.name = "黑体"
    r._element.rPr.rFonts.set(qn("w:eastAsia"), "黑体")

    info = doc.add_paragraph()
    info.alignment = WD_ALIGN_PARAGRAPH.CENTER
    ir = info.add_run("（总分 100 分，建议用时 120 分钟）")
    ir.font.size = Pt(11)

    table = doc.add_table(rows=6, cols=3)
    table.style = "Table Grid"
    headers = ["部分", "题量", "分值"]
    rows = [
        ["一、选择题", "10", "10"],
        ["二、填空题", "10", "10"],
        ["三、简答题", "1", "5"],
        ["四、算法题", "7", "70（每题10分）"],
        ["五、编程题", "1", "5"],
    ]
    for i, h in enumerate(headers):
        _set_cell_font(table.rows[0].cells[i], h, 11)
    for ri, row in enumerate(rows, start=1):
        for ci, val in enumerate(row):
            _set_cell_font(table.rows[ri].cells[ci], val)

    doc.add_page_break()

    # Section 1
    _add_heading(doc, "一、选择题（共 10 题，每题 1 分，共 10 分）")
    choices = [
        "1. 下列哪一项不属于算法五个基本性质？（　　）\nA. 有穷性　B. 确定性　C. 最优性　D. 输出",
        "2. 若 f(n)=5n²+3n，则 f(n)=（　　）\nA. O(n)　B. O(n log n)　C. O(n²)　D. O(n³)",
        "3. 若 f(n)=Ω(g(n)) 且 f(n)=O(g(n))，则 f(n)=（　　）\nA. o(g(n))　B. Θ(g(n))　C. ω(g(n))　D. 无法确定",
        "4. 快速排序平均时间复杂度为（　　）\nA. O(n)　B. O(n log n)　C. O(n²)　D. O(n² log n)",
        "5. 残缺棋盘覆盖问题采用（　　）\nA. 贪心　B. 动态规划　C. 分治法　D. 回溯法",
        "6. 活动安排问题（按结束时间最早贪心）具有（　　）\nA. 仅贪心选择性质　B. 仅最优子结构　C. 二者都有　D. 二者都无",
        "7. 归并排序 T(n)=2T(n/2)+O(n)，则 T(n)=（　　）\nA. O(n)　B. O(n log n)　C. O(n²)　D. O(n² log n)",
        "8. N 皇后回溯中，剪枝依据是（　　）\nA. 已放满 n 个皇后　B. 当前位置与已放皇后列或对角线冲突　C. 当前行无法放皇后　D. 解空间为 n!",
        "9. 0-1 背包问题（　　）\nA. 价值密度贪心必最优　B. 可用动态规划　C. 必有贪心选择性质　D. 子问题不重叠",
        "10. 下列属于 NP 完全问题的是（　　）\nA. 最小生成树　B. Dijkstra 单源最短路　C. TSP 判定版　D. 活动安排",
    ]
    for q in choices:
        _add_para(doc, q)

    doc.add_page_break()

    # Section 2
    _add_heading(doc, "二、填空题（共 10 题，每题 1 分，共 10 分）")
    blanks = [
        "1. 算法执行所需存储空间的度量称为________。",
        "2. 下列代码时间复杂度为________：\nfor i = 1 to n\n    for j = 1 to i\n        常数时间操作",
        "3. 堆排序是________排序；快排最坏时间复杂度为________。",
        "4. 矩阵 A₁(10×20)、A₂(20×5)、A₃(5×30)，最优括号________，最少乘法次数________。",
        "5. 回溯法求 n 皇后，解空间最坏约为________量级。",
        "6. 0-1 背包：W=10，物品 (2,6),(2,3),(6,5),(5,4),(4,6)，最优价值________。",
        "7. 装载问题：船载重 c=10，箱重 2,2,2,3,5,6,7，按重量从大到小贪心，总重量________。",
        "8. 无向图所有顶点度数之和 = 边数 × ________。",
        "9. 下图按顶点顺序 A→B→C→D→E 贪心着色，顶点 C 的颜色编号为________。",
        "10. 矩阵连乘 DP 时间复杂度________，空间复杂度________。",
    ]
    for b in blanks:
        _add_para(doc, b)

    _add_para(doc, "第 9 题附图：")
    doc.add_picture(str(images["coloring"]), width=Inches(5.5))
    last_paragraph = doc.paragraphs[-1]
    last_paragraph.alignment = WD_ALIGN_PARAGRAPH.CENTER

    doc.add_page_break()

    # Section 3
    _add_heading(doc, "三、简答题（1 题，共 5 分）")
    _add_para(
        doc,
        "从适用条件、求解方式、是否保存子问题结果、典型例题四个方面，比较贪心算法与动态规划；"
        "并简要说明分治法与递归的区别。",
    )

    doc.add_page_break()

    # Section 4 - Algorithm problems
    _add_heading(doc, "四、算法题（共 7 题，每题 10 分，共 70 分）")

    _add_heading(doc, "算法题 1（10 分）— 渐进时间复杂度分析", level=2)
    _add_para(doc, "（1）【4 分】用 O、Ω、Θ 给出 f(n)=3n²+2n+100 与 g(n)=n² 的关系，并简要说明。")
    _add_para(doc, "（2）【3 分】分析下列程序段时间复杂度（要求写出推导过程）：")
    _add_para(doc, "i = 1\nwhile i < n\n    j = 1\n    while j < n\n        常数时间操作\n        j = j * 2\n    i = i * 2")
    _add_para(doc, "（3）【3 分】递推式 T(n)=T(n/2)+O(1)，T(1)=O(1)，用主定理或展开法求 T(n)，并说明适用条件。")

    _add_heading(doc, "算法题 2（10 分）— 循环赛日程表（分治法）", level=2)
    _add_para(doc, "n=8 名选手进行循环赛（n 为 2 的幂），采用分治法构造日程表。")
    _add_para(doc, "（1）【3 分】说明分治策略：如何将 8 人问题分解为两个 4 人子问题，以及如何合并。")
    _add_para(doc, "（2）【4 分】写出 8 人循环赛的完整日程表（8 轮，每轮 4 场比赛）。")
    _add_para(doc, "（3）【3 分】该算法时间复杂度为多少？说明理由。")

    _add_heading(doc, "算法题 3（10 分）— 旅行商问题（动态规划）", level=2)
    _add_para(doc, "4 个城市 {0,1,2,3}，距离矩阵 D 如下（对称）：")
    tsp = doc.add_table(rows=5, cols=5)
    tsp.style = "Table Grid"
    tsp_data = [
        ["", "0", "1", "2", "3"],
        ["0", "0", "10", "15", "20"],
        ["1", "10", "0", "35", "25"],
        ["2", "15", "35", "0", "30"],
        ["3", "20", "25", "30", "0"],
    ]
    for r, row in enumerate(tsp_data):
        for c, val in enumerate(row):
            _set_cell_font(tsp.rows[r].cells[c], val)
    _add_para(doc, "从城市 0 出发，访问各城恰好一次后回到 0，求最短回路长度。")
    _add_para(doc, "（1）【3 分】定义状态 dp[S][i] 的含义。")
    _add_para(doc, "（2）【5 分】填写关键状态值及最终答案。")
    _add_para(doc, "（3）【2 分】写出状态转移方程及边界条件。")

    _add_heading(doc, "算法题 4（10 分）— Huffman 编码与 WPL", level=2)
    _add_para(doc, "字符集及权值：A(5)、B(3)、C(2)、D(2)、E(1)。")
    _add_para(doc, "（1）【6 分】构造 Huffman 树（写出每步合并过程），并画出最终树。")
    _add_para(doc, "（2）【2 分】求加权路径长度 WPL。")
    _add_para(doc, "（3）【2 分】写出各字符的 Huffman 编码。")

    _add_heading(doc, "算法题 5（10 分）— Dijkstra 单源最短路径", level=2)
    _add_para(doc, "带权有向图如下，源点为 A，求 A 到各顶点的最短距离及路径。")
    doc.add_picture(str(images["dijkstra"]), width=Inches(5.8))
    doc.paragraphs[-1].alignment = WD_ALIGN_PARAGRAPH.CENTER
    _add_para(doc, "（1）【6 分】用表格记录 Dijkstra 每一步：已确定顶点集、dist、prev。")
    _add_para(doc, "（2）【2 分】写出 A 到 E 的最短路径及长度。")
    _add_para(doc, "（3）【2 分】Dijkstra 能否处理负权边？简要说明原因。")

    _add_heading(doc, "算法题 6（10 分）— 最小生成树", level=2)
    _add_para(doc, "无向带权图 G=(V,E)，V={A,B,C,D,E,F}：")
    doc.add_picture(str(images["mst"]), width=Inches(6.0))
    doc.paragraphs[-1].alignment = WD_ALIGN_PARAGRAPH.CENTER
    _add_para(doc, "（1）【5 分】用 Kruskal 算法求 MST：边排序、选边过程、MST 边集及总权值。")
    _add_para(doc, "（2）【5 分】以 A 为起点用 Prim 算法求 MST：填表记录每步，写出 MST 边集及总权值。")

    _add_heading(doc, "算法题 7（10 分）— N 皇后问题（回溯法）", level=2)
    _add_para(doc, "（1）【3 分】8 皇后问题共有多少种解？写出回溯法伪代码框架（含冲突判断与剪枝）。")
    _add_para(doc, "（2）【4 分】在 4×4 棋盘上，用回溯法求一种解，画出最终棋盘（用 Q 表示皇后）。")
    doc.add_picture(str(images["chess_blank"]), width=Inches(2.8))
    doc.paragraphs[-1].alignment = WD_ALIGN_PARAGRAPH.CENTER
    _add_para(doc, "（3）【3 分】分析回溯法时间复杂度（最坏情况）及空间复杂度；说明 16 皇后时直接穷举是否可行。")

    doc.add_page_break()

    # Section 5
    _add_heading(doc, "五、编程题（1 题，共 5 分）")
    _add_para(doc, "题目：活动安排问题", bold=True)
    _add_para(doc, "n 个活动 (s_i, f_i)，f_i 已按非递减排序。编写程序（伪代码或任意语言均可），输出最多活动数及所选编号。")
    _add_para(doc, "输入：n=5，(1,4),(3,5),(0,6),(5,7),(8,9)")
    _add_para(doc, "要求：贪心策略（1 分）+ 核心代码（3 分）+ 输出结果（1 分）")

    doc.add_page_break()

    # Answer key
    _add_heading(doc, "参考答案", level=1)

    _add_heading(doc, "一、选择题", level=2)
    _add_para(doc, "1C  2C  3B  4B  5C  6C  7B  8B  9B  10C")

    _add_heading(doc, "二、填空题", level=2)
    _add_para(
        doc,
        "1.空间复杂度  2.O(n²)  3.不稳定、O(n²)  4.(A₁A₂)A₃、2500  5.O(n!)  6.15  7.10  8.2  9.3  10.O(n³)、O(n²)",
    )

    _add_heading(doc, "三、简答题（要点）", level=2)
    _add_para(
        doc,
        "贪心：需贪心选择性质+最优子结构；每步局部最优；一般不存子问题；例：活动安排。\n"
        "DP：需最优子结构+重叠子问题；填表/自底向上；保存子问题结果；例：矩阵连乘、0-1背包。\n"
        "分治 vs 递归：分治将问题分解为独立子问题再合并；递归是程序设计技巧，分治通常用递归实现。",
    )

    _add_heading(doc, "四、算法题（要点）", level=2)
    algo_ans = [
        "题1：f(n)=Θ(n²)；双重对数循环 O(log²n)；T(n)=O(log n)。",
        "题2：8人分两组4人构造后合并；8轮对阵如 1-8,2-7,3-6,4-5 等；O(n²)。",
        "题3：dp[S][i] 为从0出发访问S、当前在i的最短路；最终约80（需完整填表）；转移 dp[S][i]=min{dp[S-{i}][j]+D[j][i]}。",
        "题4：逐步合并 E+D→3, C+3→5, B+5→8, A+8→13；WPL=46；编码如 E=000,D=001,C=01,B=10,A=11。",
        "题5：A→C→D→E 长度7；不能处理负权边。",
        "题6：Kruskal/Prim 均得 MST 权值31。",
        "题7：92种解；4×4一种解见下图；最坏O(n!)，空间O(n)，16皇后穷举不可行。",
    ]
    for a in algo_ans:
        _add_para(doc, a)

    _add_para(doc, "算法题 7 附图（4×4 一种解）：")
    doc.add_picture(str(images["chess_answer"]), width=Inches(2.8))
    doc.paragraphs[-1].alignment = WD_ALIGN_PARAGRAPH.CENTER

    _add_heading(doc, "五、编程题", level=2)
    _add_para(doc, "贪心：按结束时间最早选择不冲突活动。输出：3 个活动，编号 {1, 4, 5}。")

    doc.save(DOCX_PATH)
    return DOCX_PATH


def main():
    images = generate_images()
    path = build_document(images)
    print(f"Generated: {path}")
    print(f"Images: {IMG_DIR}")


if __name__ == "__main__":
    main()
