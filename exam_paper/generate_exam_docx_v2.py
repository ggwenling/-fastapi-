# -*- coding: utf-8 -*-
"""Generate a second Algorithm Design & Analysis mock exam paper."""

from __future__ import annotations

from pathlib import Path

from docx import Document
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.oxml.ns import qn
from docx.shared import Cm, Inches, Pt, RGBColor


BASE_DIR = Path(__file__).resolve().parent
IMG_DIR = BASE_DIR / "images"
OUTPUT = BASE_DIR / "算法设计与分析模拟试卷_按考点新编.docx"


def set_east_asia(run, font_name: str) -> None:
    run.font.name = font_name
    run._element.rPr.rFonts.set(qn("w:eastAsia"), font_name)


def add_para(doc: Document, text: str, bold: bool = False, size: int = 10.5, center: bool = False):
    p = doc.add_paragraph()
    if center:
        p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    run = p.add_run(text)
    run.bold = bold
    run.font.size = Pt(size)
    set_east_asia(run, "宋体")
    return p


def add_heading(doc: Document, text: str, level: int = 1):
    h = doc.add_heading(text, level=level)
    for run in h.runs:
        set_east_asia(run, "黑体")
        run.font.color.rgb = RGBColor(0, 0, 0)
    return h


def set_cell(cell, text: str, size: int = 10.5) -> None:
    cell.text = text
    for paragraph in cell.paragraphs:
        paragraph.paragraph_format.space_after = Pt(0)
        for run in paragraph.runs:
            run.font.size = Pt(size)
            set_east_asia(run, "宋体")


def center_last_picture(doc: Document) -> None:
    doc.paragraphs[-1].alignment = WD_ALIGN_PARAGRAPH.CENTER


def add_image(doc: Document, filename: str, width: float) -> None:
    path = IMG_DIR / filename
    doc.add_picture(str(path), width=Inches(width))
    center_last_picture(doc)


def build_document() -> Path:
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
    run = title.add_run("算法设计与分析 · 模拟试卷（二）")
    run.bold = True
    run.font.size = Pt(18)
    set_east_asia(run, "黑体")

    subtitle = doc.add_paragraph()
    subtitle.alignment = WD_ALIGN_PARAGRAPH.CENTER
    sr = subtitle.add_run("（按复习考点新编，总分 100 分，建议用时 120 分钟）")
    sr.font.size = Pt(11)
    set_east_asia(sr, "宋体")

    summary = doc.add_table(rows=6, cols=3)
    summary.style = "Table Grid"
    headers = ["部分", "题量", "分值"]
    rows = [
        ["一、选择题", "10", "10"],
        ["二、填空题", "10", "10"],
        ["三、简答题", "1", "5"],
        ["四、算法题", "7", "70（每题10分）"],
        ["五、编程题", "1", "5"],
    ]
    for i, h in enumerate(headers):
        set_cell(summary.rows[0].cells[i], h, 11)
    for r, row in enumerate(rows, start=1):
        for c, val in enumerate(row):
            set_cell(summary.rows[r].cells[c], val)

    doc.add_page_break()

    add_heading(doc, "一、选择题（共 10 题，每题 1 分，共 10 分）")
    choices = [
        "1. 一个算法必须在执行有限步后结束，这体现了算法的（　　）\nA. 输入性　B. 输出性　C. 有穷性　D. 可读性",
        "2. 若程序段中有两个顺序执行的循环，每个循环均执行 n 次，则总时间复杂度为（　　）\nA. O(1)　B. O(n)　C. O(n²)　D. O(2ⁿ)",
        "3. 对于 f(n)=4n³+20n²+100，下列说法正确的是（　　）\nA. f(n)=Θ(n²)　B. f(n)=Θ(n³)　C. f(n)=O(n²)　D. f(n)=Ω(n⁴)",
        "4. 渐进符号中表示函数增长紧确界的是（　　）\nA. O　B. Ω　C. Θ　D. o",
        "5. 快速排序在平均情况下的时间复杂度是（　　）\nA. O(n)　B. O(n log n)　C. O(n²)　D. O(log n)",
        "6. 下列问题通常适合用回溯法求解的是（　　）\nA. 活动安排　B. 棋盘覆盖　C. n 皇后问题　D. 堆排序",
        "7. 贪心法求解活动安排问题时，通常优先选择（　　）\nA. 开始时间最早的活动　B. 持续时间最长的活动　C. 结束时间最早的活动　D. 权值最大的活动",
        "8. 分治法的基本思想是（　　）\nA. 保存所有子问题结果　B. 每步选局部最优　C. 分解、求解、合并　D. 穷举所有可能解",
        "9. 矩阵连乘问题采用动态规划，是因为它具有（　　）\nA. 贪心选择性质　B. 最优子结构和重叠子问题　C. 无后效性但无重叠　D. 负权边",
        "10. 关于最小生成树，下列说法正确的是（　　）\nA. 只适用于有向图　B. 必须包含图中所有边　C. 对 n 个顶点应包含 n-1 条边　D. 总权值一定唯一",
    ]
    for q in choices:
        add_para(doc, q)

    doc.add_page_break()

    add_heading(doc, "二、填空题（共 10 题，每题 1 分，共 10 分）")
    blanks = [
        "1. 衡量算法运行所需时间随输入规模增长变化的函数称为________复杂度。",
        "2. 若一段代码只有常数次赋值、加法和输出操作，则时间复杂度为________。",
        "3. 堆排序的平均时间复杂度为________；快速排序最坏时间复杂度为________。",
        "4. 矩阵 A₁(5×10)、A₂(10×3)、A₃(3×12)，最优加括号方式为________，最少数乘次数为________。",
        "5. 回溯法求解 n 皇后问题时，常用剪枝条件包括列冲突和________冲突。",
        "6. 0-1 背包中，背包容量 W=8，物品重量价值为 (2,3)、(3,4)、(4,5)、(5,8)，最大价值为________。",
        "7. 装载问题中，轮船载重量为 15，集装箱重量为 8、7、6、5、4，贪心装载可装总重量为________。",
        "8. 无向图中，所有顶点度数之和等于边数的________倍。",
        "9. 图着色问题中，相邻顶点不能使用________颜色。",
        "10. TSP 动态规划中，状态 D(i,S) 中的 S 表示________的城市集合。",
    ]
    for b in blanks:
        add_para(doc, b)

    add_para(doc, "第 9 题附图：")
    add_image(doc, "graph_coloring.png", 5.4)

    doc.add_page_break()

    add_heading(doc, "三、简答题（1 题，共 5 分）")
    add_para(doc, "简述贪心算法、动态规划、分治法和递归法的区别。要求从核心思想、子问题关系、是否保存子问题结果、典型应用四个方面作答。")

    doc.add_page_break()

    add_heading(doc, "四、算法题（共 7 题，每题 10 分，共 70 分）")

    add_heading(doc, "算法题 1（10 分）— 渐进复杂度与递推分析", level=2)
    add_para(doc, "（1）【3 分】判断下列命题是否正确，并说明理由：n log n = O(n²)，n² = Ω(n log n)，n² = O(n log n)。")
    add_para(doc, "（2）【4 分】分析下列程序段的时间复杂度：")
    add_para(doc, "for i in range(n):\n    j = 1\n    while j < n:\n        常数时间操作\n        j = j * 2")
    add_para(doc, "（3）【3 分】用主定理求 T(n)=2T(n/2)+n，T(1)=1 的渐进复杂度。")

    add_heading(doc, "算法题 2（10 分）— 循环赛日程表", level=2)
    add_para(doc, "有 8 名选手进行循环赛，每名选手需与其他 7 名选手各赛一场。")
    add_para(doc, "（1）【3 分】说明循环赛日程表的分治构造思想。")
    add_para(doc, "（2）【4 分】给出 8 名选手的完整比赛日程表。")
    add_para(doc, "（3）【3 分】分析该构造算法的时间复杂度。")

    add_heading(doc, "算法题 3（10 分）— TSP 动态规划法", level=2)
    add_para(doc, "旅行售货员从城市 1 出发，访问城市 2、3、4、5 后回到城市 1。距离矩阵如下：")
    tsp = doc.add_table(rows=6, cols=6)
    tsp.style = "Table Grid"
    tsp_data = [
        ["", "1", "2", "3", "4", "5"],
        ["1", "0", "3", "6", "7", "9"],
        ["2", "3", "0", "2", "8", "5"],
        ["3", "6", "2", "0", "4", "3"],
        ["4", "7", "8", "4", "0", "6"],
        ["5", "9", "5", "3", "6", "0"],
    ]
    for r, row in enumerate(tsp_data):
        for c, val in enumerate(row):
            set_cell(tsp.rows[r].cells[c], val)
    add_para(doc, "（1）【3 分】定义状态 D(i,S)，并写出边界条件。")
    add_para(doc, "（2）【4 分】写出状态转移方程，并计算关键状态值。")
    add_para(doc, "（3）【3 分】求最短回路长度，并写出一条最优路径。")

    add_heading(doc, "算法题 4（10 分）— Huffman 树与带权路径长度", level=2)
    add_para(doc, "已知字符权值：a:7，b:5，c:2，d:4，e:9，f:12。")
    add_para(doc, "（1）【5 分】写出 Huffman 树的构造过程。")
    add_para(doc, "（2）【3 分】求该 Huffman 树的带权路径长度 WPL。")
    add_para(doc, "（3）【2 分】写出一种可能的 Huffman 编码。")

    add_heading(doc, "算法题 5（10 分）— Dijkstra 单源最短路径", level=2)
    add_para(doc, "有向带权图如下，源点为 A。")
    add_image(doc, "dijkstra_graph.png", 5.8)
    add_para(doc, "（1）【6 分】按 Dijkstra 算法填写每一步 dist 值和已确定顶点集合。")
    add_para(doc, "（2）【2 分】写出 A 到 E 的最短路径和长度。")
    add_para(doc, "（3）【2 分】说明 Dijkstra 算法为什么不适用于含负权边的图。")

    add_heading(doc, "算法题 6（10 分）— 最小生成树", level=2)
    add_para(doc, "无向带权图如下：")
    add_image(doc, "mst_graph.png", 5.9)
    add_para(doc, "（1）【5 分】使用 Prim 算法求最小生成树，写出每一步选边过程。")
    add_para(doc, "（2）【5 分】使用 Kruskal 算法求最小生成树，写出边排序、选边过程和总权值。")

    add_heading(doc, "算法题 7（10 分）— n 皇后问题与回溯法", level=2)
    add_para(doc, "（1）【3 分】写出 n 皇后问题的约束条件。")
    add_para(doc, "（2）【4 分】在 4×4 棋盘上给出一种可行解。")
    add_image(doc, "chessboard_4x4_blank.png", 2.7)
    add_para(doc, "（3）【3 分】说明 8 皇后和 16 皇后直接穷举的复杂性差异，并写出回溯法剪枝思想。")

    doc.add_page_break()

    add_heading(doc, "五、编程题（1 题，共 5 分）")
    add_para(doc, "题目：0-1 背包动态规划", bold=True)
    add_para(doc, "给定 n 个物品，第 i 个物品重量为 w[i]，价值为 v[i]，背包容量为 W。")
    add_para(doc, "请编写伪代码或程序，使用动态规划求最大价值。要求给出状态定义、转移方程、初始化和核心循环。")
    add_para(doc, "测试数据：W=10，物品 (重量,价值)：(2,6)、(2,3)、(6,5)、(5,4)、(4,6)。")

    doc.add_page_break()

    add_heading(doc, "参考答案", level=1)
    add_heading(doc, "一、选择题", level=2)
    add_para(doc, "1C  2B  3B  4C  5B  6C  7C  8C  9B  10C")
    add_heading(doc, "二、填空题", level=2)
    add_para(doc, "1.时间  2.O(1)  3.O(n log n)、O(n²)  4.(A₁A₂)A₃、330  5.对角线  6.12  7.15  8.2  9.相同  10.尚未访问")
    add_heading(doc, "三、简答题（要点）", level=2)
    add_para(doc, "贪心：每步选当前最优，适合有贪心选择性质的问题。\n动态规划：分解为重叠子问题，保存子问题结果，适合最优子结构和重叠子问题。\n分治：分成相互独立子问题，分别求解再合并。\n递归：函数调用自身，是实现分治、回溯等思想的程序方法。")
    add_heading(doc, "四、算法题（答案要点）", level=2)
    answers = [
        "题1：前两项正确，第三项错误；程序复杂度 O(n log n)；T(n)=Θ(n log n)。",
        "题2：采用分治构造 4 人表再扩展到 8 人表；时间复杂度 O(n²)。",
        "题3：D(i,S)=min{d(i,j)+D(j,S-{j})}，D(i,∅)=d(i,1)；最短回路可得 1-2-3-5-4-1，长度 21。",
        "题4：按最小权值逐步合并，WPL=97；编码不唯一，满足前缀码即可。",
        "题5：A 到 E 最短路径 A-C-D-E，长度 7；负权边会破坏已确定最短距离的贪心前提。",
        "题6：MST 总权值为 31；Prim 与 Kruskal 结果边集可不同但总权值相同。",
        "题7：任意两个皇后不能同行、同列、同对角线；4×4 解如 (1,2),(2,4),(3,1),(4,3)。",
    ]
    for a in answers:
        add_para(doc, a)
    add_para(doc, "算法题 7 附图（4×4 一种解）：")
    add_image(doc, "chessboard_4x4_answer.png", 2.7)
    add_heading(doc, "五、编程题（答案要点）", level=2)
    add_para(doc, "状态 dp[j] 表示容量 j 的最大价值；转移 dp[j]=max(dp[j], dp[j-w[i]]+v[i])，j 从 W 递减到 w[i]。测试数据最优价值为 15。")

    doc.save(OUTPUT)
    return OUTPUT


if __name__ == "__main__":
    print(f"Generated: {build_document()}")
