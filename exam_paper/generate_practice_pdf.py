# -*- coding: utf-8 -*-
"""Generate 3 practice sets (MCQ + fill-in-blank) as printable PDF."""

from __future__ import annotations

import math
from pathlib import Path

import matplotlib.pyplot as plt
from matplotlib.patches import Circle, FancyArrowPatch
from reportlab.lib import colors
from reportlab.lib.enums import TA_CENTER, TA_LEFT
from reportlab.lib.pagesizes import A4
from reportlab.lib.styles import ParagraphStyle, getSampleStyleSheet
from reportlab.lib.units import cm
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont
from reportlab.platypus import (
    Image,
    PageBreak,
    Paragraph,
    SimpleDocTemplate,
    Spacer,
    Table,
    TableStyle,
)

plt.rcParams["font.sans-serif"] = ["Microsoft YaHei", "SimHei", "DejaVu Sans"]
plt.rcParams["axes.unicode_minus"] = False

OUTPUT_DIR = Path(__file__).resolve().parent
IMG_DIR = OUTPUT_DIR / "practice_images"
PDF_PATH = OUTPUT_DIR / "算法设计与分析_选择题填空题_三套练习.pdf"

FONT_PATHS = [
    Path(r"C:\Windows\Fonts\msyh.ttc"),
    Path(r"C:\Windows\Fonts\simhei.ttf"),
    Path(r"C:\Windows\Fonts\simsun.ttc"),
]


def register_font() -> str:
    for fp in FONT_PATHS:
        if fp.exists():
            name = "ExamCN"
            pdfmetrics.registerFont(TTFont(name, str(fp)))
            return name
    raise FileNotFoundError("No Chinese font found on system")


def _normalize(x, y, cx, cy, r=0.055):
    dx, dy = x - cx, y - cy
    dist = math.hypot(dx, dy) or 1.0
    return cx + dx / dist * r, cy + dy / dist * r


def draw_graph(filename, nodes, edges, pos, directed=False, warm=None, title=None):
    warm = warm or set(nodes[: max(1, len(nodes) // 2)])
    fig, ax = plt.subplots(figsize=(6.5, 4.8), facecolor="#000000")
    ax.set_facecolor("#000000")
    ax.axis("off")
    if title:
        ax.text(0.5, 1.03, title, transform=ax.transAxes, ha="center", fontsize=11, color="#CCCCCC")

    for edge in edges:
        u, v = edge[0], edge[1]
        w = edge[2] if len(edge) > 2 else None
        x1, y1 = pos[u]
        x2, y2 = pos[v]
        sx, sy = _normalize(x1, y1, x2, y2)
        ex, ey = _normalize(x2, y2, x1, y1)
        style = "Simple,tail_width=0.5,head_width=4,head_length=6" if directed else "-"
        ax.add_patch(
            FancyArrowPatch(
                (sx, sy), (ex, ey), arrowstyle=style, color="#9AA0A6", linewidth=1.6, zorder=2
            )
        )
        if w is not None:
            ax.text((x1 + x2) / 2, (y1 + y2) / 2 + 0.03, str(w), color="#FF6B35", fontsize=12, ha="center", fontweight="bold", zorder=6)

    for node in nodes:
        x, y = pos[node]
        glow = "#FFE680" if node in warm else "#66CCFF"
        fill = "#FFF8DC" if node in warm else "#3399FF"
        for radius, alpha in [(0.11, 0.12), (0.085, 0.22), (0.065, 0.45)]:
            ax.add_patch(Circle((x, y), radius, color=glow, alpha=alpha, zorder=3))
        ax.add_patch(Circle((x, y), 0.05, facecolor=fill, edgecolor="#FFFFFF", linewidth=1.4, zorder=4))
        ax.text(x, y, node, ha="center", va="center", fontsize=13, fontweight="bold", color="#111111", zorder=5)

    xs = [pos[n][0] for n in nodes]
    ys = [pos[n][1] for n in nodes]
    pad = 0.25
    ax.set_xlim(min(xs) - pad, max(xs) + pad)
    ax.set_ylim(min(ys) - pad, max(ys) + pad)
    out = IMG_DIR / filename
    fig.savefig(out, dpi=160, bbox_inches="tight", facecolor="#000000", pad_inches=0.12)
    plt.close(fig)
    return out


def generate_images():
    IMG_DIR.mkdir(parents=True, exist_ok=True)
    return {
        "g1": draw_graph(
            "set1_coloring.png",
            ["A", "B", "C", "D", "E"],
            [("A", "B"), ("A", "C"), ("B", "C"), ("B", "D"), ("C", "D"), ("D", "E")],
            {"A": (0, 1), "B": (1, 1.5), "C": (2, 1), "D": (2.5, 0), "E": (3.5, 0.2)},
            directed=False,
            title="图着色（无向图）",
        ),
        "g2": draw_graph(
            "set2_coloring.png",
            ["1", "2", "3", "4", "5"],
            [("1", "2"), ("1", "3"), ("2", "3"), ("2", "4"), ("3", "4"), ("4", "5")],
            {"1": (0, 1), "2": (1, 1.6), "3": (2, 0.8), "4": (2.8, 0.2), "5": (3.8, 0.5)},
            directed=False,
            title="图着色（无向图）",
        ),
        "g3": draw_graph(
            "set3_graph.png",
            ["A", "B", "C", "D"],
            [("A", "B", 3), ("A", "C", 5), ("B", "D", 2), ("C", "D", 4)],
            {"A": (0, 1), "B": (1.2, 1.6), "C": (1.2, 0.3), "D": (2.6, 1)},
            directed=True,
            title="有向带权图",
        ),
    }


SETS = [
    {
        "title": "第一套",
        "mcq": [
            "1. 下列哪一项不属于算法五个基本性质？（　）\nA. 有穷性　B. 确定性　C. 可行性　D. 最优性",
            "2. 若 f(n)=4n²+n，则 f(n)=（　）\nA. O(n)　B. O(n log n)　C. O(n²)　D. O(2ⁿ)",
            "3. 若 f(n)=O(g(n))，则下列说法正确的是（　）\nA. f(n) 的增长速度不低于 g(n)\nB. f(n) 是 g(n) 的渐近上界\nC. 对任意 n 都有 f(n)≤g(n)\nD. f(n) 与 g(n) 相等",
            "4. 快速排序最坏情况时间复杂度为（　）\nA. O(n)　B. O(n log n)　C. O(n²)　D. O(n² log n)",
            "5. 残缺棋盘覆盖问题采用的主要算法思想是（　）\nA. 贪心　B. 动态规划　C. 分治法　D. 回溯法",
            "6. 活动安排问题按结束时间最早贪心选择，具有（　）\nA. 仅贪心选择性质　B. 仅最优子结构\nC. 二者都有　D. 二者都无",
            "7. 二分查找 T(n)=T(n/2)+O(1)，则 T(n)=（　）\nA. O(1)　B. O(log n)　C. O(n)　D. O(n log n)",
            "8. 回溯法求解 N 皇后时，剪枝的主要依据是（　）\nA. 已放满 n 个皇后\nB. 当前位置与已放皇后在列或对角线冲突\nC. 当前行无法放皇后\nD. 解空间为 n!",
            "9. 关于 0-1 背包问题，下列说法正确的是（　）\nA. 按价值密度贪心一定最优\nB. 可用动态规划求解\nC. 一定具有贪心选择性质\nD. 子问题不会重叠",
            "10. 下列问题属于 NP 完全问题的是（　）\nA. 最小生成树　B. 单源最短路(Dijkstra)\nC. 哈密顿回路判定　D. 活动安排",
        ],
        "mcq_ans": "D C B C C C B B B C",
        "blank": [
            "1. 算法执行所需存储空间的度量称为________。",
            "2. 下列代码时间复杂度为________：\nfor i=1 to n\n  for j=1 to i\n    常数时间操作",
            "3. 堆排序是________（填稳定/不稳定）排序；快排最坏复杂度________。",
            "4. 矩阵 A₁(10×20)、A₂(20×5)、A₃(5×30)，最优括号________，最少乘法次数________。",
            "5. 回溯法求 n 皇后，解空间最坏约为________量级。",
            "6. 0-1背包：W=10，物品(2,6)(2,3)(6,5)(5,4)(4,6)，最优价值________。",
            "7. 装载问题：c=10，箱重2,2,2,3,5,6,7，按重量从大到小贪心，总重量________。",
            "8. 无向图所有顶点度数之和等于边数的________倍。",
            "9. 下图按 A→B→C→D→E 顺序贪心着色，顶点 C 的颜色编号为________。",
            "10. 矩阵连乘 DP 时间复杂度________，空间复杂度________。",
        ],
        "blank_ans": "空间复杂度；O(n²)；不稳定、O(n²)；(A₁A₂)A₃、2500；O(n!)；15；10；2；3；O(n³)、O(n²)",
        "graph_key": "g1",
    },
    {
        "title": "第二套",
        "mcq": [
            "1. 算法的“确定性”是指（　）\nA. 算法必须在有限步内结束\nB. 每一步都有确切含义，无二义性\nC. 每一步都可执行\nD. 必须有输入输出",
            "2. 若 f(n)=n log n + 3n，则 f(n)=（　）\nA. O(n)　B. O(n log n)　C. O(n²)　D. O(log n)",
            "3. f(n)=Θ(g(n)) 的含义是（　）\nA. f 是 g 的上界　B. f 是 g 的下界\nC. f 与 g 同阶　D. f 恒小于 g",
            "4. 快速排序平均时间复杂度为（　）\nA. O(n)　B. O(n log n)　C. O(n²)　D. O(n³)",
            "5. 归并排序采用的主要算法思想是（　）\nA. 贪心　B. 动态规划　C. 分治法　D. 回溯法",
            "6. 动态规划适用的关键条件之一是（　）\nA. 贪心选择性质　B. 重叠子子问题\nC. 无后效性即可　D. 解空间可枚举",
            "7. 棋盘覆盖问题 T(n)=4T(n/2)+O(1)，则 T(n)=（　）\nA. O(n)　B. O(n²)　C. O(n log n)　D. O(log n)",
            "8. 回溯法与穷举相比的主要优势是（　）\nA. 一定能降低最坏复杂度到多项式\nB. 通过剪枝减少无效搜索\nC. 不需要递归实现\nD. 只适用于图论问题",
            "9. 分数背包问题通常用________求解最优，0-1背包通常用________。",
            "10. 下列可用贪心算法且保证最优的是（　）\nA. 0-1背包　B. 哈夫曼编码　C. 矩阵连乘　D. TSP",
        ],
        "mcq_ans": "B B C B C B B B (见解析) B",
        "blank": [
            "1. 衡量算法运行时间随输入规模增长趋势的度量称为________。",
            "2. 下列代码时间复杂度为________：\nfor i=1 to n\n  j=n\n  while j>0\n    j=j/2\n    常数时间操作",
            "3. 归并排序是________排序；其空间复杂度为________。",
            "4. 矩阵 A₁(5×10)、A₂(10×3)、A₃(3×12)，最优括号________，最少乘法次数________。",
            "5. 4 皇后问题共有________种解。",
            "6. 0-1背包：W=8，物品(3,4)(4,5)(2,3)(5,6)，最优价值________。",
            "7. 装载问题：c=15，箱重4,5,6,7,8,9，按重量从大到小贪心，总重量________。",
            "8. 具有 n 个顶点的无向图，最少有________条边才能连通。",
            "9. 下图按 1→2→3→4→5 贪心着色，顶点 3 的颜色编号为________。",
            "10. 用 Kruskal 求 MST，主要步骤是：排序边 + ________判环。",
        ],
        "blank_ans": "时间复杂度；O(n log n)；稳定、O(n)；(A₁A₂)A₃、150；2；9；15；n-1；3；并查集",
        "graph_key": "g2",
    },
    {
        "title": "第三套",
        "mcq": [
            "1. 算法的“有穷性”是指（　）\nA. 输入个数有限\nB. 算法在有限步内必须结束\nC. 输出个数有限\nD. 存储空间有限",
            "2. 若 f(n)=2ⁿ+n³，则 f(n)=（　）\nA. O(n³)　B. O(2ⁿ)　C. O(n!)　D. O(n²)",
            "3. 下列关系正确的是（　）\nA. n²=O(n³)　B. n³=O(n²)　C. log n=O(n²)　D. 以上 A、C 都对",
            "4. 下列排序算法中，最坏情况为 O(n log n) 的是（　）\nA. 快速排序　B. 堆排序　C. 冒泡排序　D. 插入排序",
            "5. 循环赛日程表问题（n 为 2 的幂）采用（　）\nA. 贪心　B. 动态规划　C. 分治法　D. 回溯法",
            "6. 最优子结构是指（　）\nA. 每步选当前最优　B. 最优解包含子问题最优解\nC. 子问题重叠　D. 可用回溯求解",
            "7. 矩阵连乘 DP 的时间复杂度为（　）\nA. O(n²)　B. O(n³)　C. O(2ⁿ)　D. O(n!)",
            "8. N 皇后问题 8×8 共有（　）种解\nA. 12　B. 92　C. 256　D. 40320",
            "9. 下列关于图的说法正确的是（　）\nA. 有向图顶点度数之和等于 2|E|\nB. 无向图边数最多为 n(n-1)/2\nC. 连通图边数至少 n-1\nD. 以上都对",
            "10. Prim 算法与 Kruskal 算法都用于求（　）\nA. 最短路径　B. 最小生成树　C. 拓扑排序　D. 关键路径",
        ],
        "mcq_ans": "B B D B C B B B D B",
        "blank": [
            "1. 算法设计中，把大问题分解为相同类型子问题求解的思想称为________。",
            "2. 下列代码时间复杂度为________：\nfor i=1 to n\n  for j=1 to n\n    for k=1 to n\n      常数时间操作",
            "3. 快速排序是________排序；归并排序最坏时间复杂度________。",
            "4. 矩阵 A₁(2×3)、A₂(3×4)、A₃(4×5)，最优括号________，最少乘法次数________。",
            "5. 回溯法求排列 n! 个解，其解空间大小为________。",
            "6. 0-1背包：W=7，物品(2,3)(3,4)(4,5)(1,2)，最优价值________。",
            "7. 装载问题：c=12，箱重3,4,5,6,7，按重量从大到小贪心，总重量________。",
            "8. 下图共有________条边；顶点 A 的出度为________。",
            "9. 哈夫曼编码是一种________（填前缀/后缀）编码。",
            "10. Dijkstra 算法不能处理________权边；时间复杂度（二叉堆）为________。",
        ],
        "blank_ans": "分治法；O(n³)；不稳定、O(n log n)；(A₁A₂)A₃、50；n!；7；12；4、2；前缀；负、O(E log V)",
        "graph_key": "g3",
    },
]


def build_pdf(font_name: str, images: dict[str, Path]) -> Path:
    doc = SimpleDocTemplate(
        str(PDF_PATH),
        pagesize=A4,
        leftMargin=2 * cm,
        rightMargin=2 * cm,
        topMargin=1.8 * cm,
        bottomMargin=1.8 * cm,
        title="算法设计与分析练习",
    )

    styles = getSampleStyleSheet()
    title_style = ParagraphStyle(
        "TitleCN",
        parent=styles["Heading1"],
        fontName=font_name,
        fontSize=16,
        leading=22,
        alignment=TA_CENTER,
        spaceAfter=10,
    )
    h_style = ParagraphStyle(
        "HCN",
        parent=styles["Heading2"],
        fontName=font_name,
        fontSize=13,
        leading=18,
        spaceBefore=8,
        spaceAfter=6,
    )
    body = ParagraphStyle(
        "BodyCN",
        parent=styles["Normal"],
        fontName=font_name,
        fontSize=10.5,
        leading=16,
        alignment=TA_LEFT,
        spaceAfter=4,
    )
    small = ParagraphStyle(
        "SmallCN",
        parent=body,
        fontSize=9.5,
        leading=14,
        textColor=colors.HexColor("#333333"),
    )

    story = []
    story.append(Paragraph("算法设计与分析 · 选择题 & 填空题练习", title_style))
    story.append(Paragraph("（共 3 套，每套 10 道选择题 + 10 道填空题，每题 1 分，共 20 分）", body))
    story.append(Spacer(1, 0.3 * cm))

    for idx, s in enumerate(SETS):
        if idx > 0:
            story.append(PageBreak())
        story.append(Paragraph(f"{s['title']}（20 分）", h_style))
        story.append(Paragraph("姓名：________　　学号：________　　得分：________", body))
        story.append(Spacer(1, 0.2 * cm))

        story.append(Paragraph("一、选择题（每题 1 分，共 10 分）", h_style))
        for q in s["mcq"]:
            story.append(Paragraph(q.replace("\n", "<br/>"), body))
            story.append(Spacer(1, 0.12 * cm))

        story.append(Spacer(1, 0.15 * cm))
        story.append(Paragraph("二、填空题（每题 1 分，共 10 分）", h_style))
        for i, q in enumerate(s["blank"]):
            story.append(Paragraph(q.replace("\n", "<br/>"), body))
            if i == 8 and s.get("graph_key"):
                img_path = images[s["graph_key"]]
                story.append(Spacer(1, 0.1 * cm))
                story.append(Image(str(img_path), width=13 * cm, height=8.5 * cm))
                story.append(Spacer(1, 0.1 * cm))

    story.append(PageBreak())
    story.append(Paragraph("参考答案", title_style))
    story.append(Spacer(1, 0.2 * cm))

    for s in SETS:
        story.append(Paragraph(f"{s['title']}", h_style))
        ans_table = Table(
            [
                ["选择题答案", s["mcq_ans"]],
                ["填空题答案", s["blank_ans"]],
            ],
            colWidths=[3 * cm, 13.5 * cm],
        )
        ans_table.setStyle(
            TableStyle(
                [
                    ("FONTNAME", (0, 0), (-1, -1), font_name),
                    ("FONTSIZE", (0, 0), (-1, -1), 10),
                    ("GRID", (0, 0), (-1, -1), 0.5, colors.grey),
                    ("VALIGN", (0, 0), (-1, -1), "TOP"),
                    ("BACKGROUND", (0, 0), (0, -1), colors.HexColor("#F0F0F0")),
                ]
            )
        )
        story.append(ans_table)
        story.append(Spacer(1, 0.2 * cm))

    story.append(Paragraph("验算提示（教师用）", h_style))
    tips = [
        "第一套 填空6：选物品1,2,5 → 6+3+6=15。填空7：装7和3 → 总重10。",
        "第二套 填空4：(A₁A₂)A₃=5×10×3+5×3×12=330。填空6：选(3,4)+(4,5) → 价值9。填空7：9+6=15。",
        "第三套 填空4：(A₁A₂)A₃=2×3×4+2×4×5=64。填空6：选(3,4)+(4,5) → 价值9。填空7：7+5=12。",
    ]
    for t in tips:
        story.append(Paragraph(t, small))

    doc.build(story)
    return PDF_PATH


def main():
    # Fix set 2 calculations before building
  # Set 2 matrix: A1(5×10), A2(10×3), A3(3×12)
  # (A1A2)A3: 5*10*3=150, then 5*3*12=180, total 330
  # A1(A2A3): 10*3*12=360, 5*10*12=600, total 960
  # So answer should be (A1A2)A3, 330 not 150
    SETS[1]["blank"][3] = "4. 矩阵 A₁(5×10)、A₂(10×3)、A₃(3×12)，最优括号________，最少乘法次数________。"
    SETS[1]["blank_ans"] = "时间复杂度；O(n log n)；稳定、O(n)；(A₁A₂)A₃、330；2；9；15；n-1；3；并查集"

    # Set 2 knapsack W=8: items (3,4)(4,5)(2,3)(5,6)
    # Best: (4,5)+(3,4) w=7 v=9
    SETS[1]["blank"][5] = "6. 0-1背包：W=8，物品(3,4)(4,5)(2,3)(5,6)，最优价值________。"

    # Set 2 loading c=15, weights 4,5,6,7,8,9 greedy largest first:
    # 9+6=15 ✓
    SETS[1]["blank"][6] = "7. 装载问题：c=15，箱重4,5,6,7,8,9，按重量从大到小贪心，总重量________。"

    # Set 3 matrix A1(2×3), A2(3×4), A3(4×5)
    # (A1A2)A3: 2*3*4=24, 2*4*5=40, total 64
    # A1(A2A3): 3*4*5=60, 2*3*5=30, total 90
    # So (A1A2)A3, 64 not 50
    SETS[2]["blank"][3] = "4. 矩阵 A₁(2×3)、A₂(3×4)、A₃(4×5)，最优括号________，最少乘法次数________。"
    SETS[2]["blank_ans"] = "分治法；O(n³)；不稳定、O(n log n)；(A₁A₂)A₃、64；n!；9；12；4、2；前缀；负、O(E log V)"

    # Set 3 loading c=12, weights 3,4,5,6,7: 7+5=12 ✓

    # Fix set 2 MCQ question 9 - it's fill in blank style in MCQ, change to proper MCQ
    SETS[1]["mcq"][8] = (
        "9. 关于背包问题，下列说法正确的是（　）\n"
        "A. 0-1背包按价值密度贪心一定最优\n"
        "B. 分数背包可用贪心，0-1背包常用动态规划\n"
        "C. 两种背包都没有最优子结构\n"
        "D. 0-1背包一定可用分治法"
    )
    SETS[1]["mcq_ans"] = "B B C B C B B B B B"

    font = register_font()
    images = generate_images()
    path = build_pdf(font, images)
    print(f"PDF: {path}")


if __name__ == "__main__":
    main()
