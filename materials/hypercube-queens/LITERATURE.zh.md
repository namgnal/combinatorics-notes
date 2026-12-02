# 针对四格边长皇后猜想的查重记录

查阅日期为 2026-12-02。本次查阅的范围如下。这些来源可以支持对选题和已知工作的说明，不能据此确定全球发表优先权。

* [Langlois-Rémillard、Müßig 和 Roldán 的期刊论文](https://doi.org/10.1007/s40687-024-00492-5) 在猜想 26 明确提出对所有 $d\ge4$ 的等式，表 4 列出低维结果。普通棋盘上的皇后可沿任一非零 $\{-1,0,1\}^d$ 方向走任意合法步数。
* [Kunt，*The n-Queens Problem in Higher Dimensions*](https://arxiv.org/abs/2406.06260)，§4.3，定理 13 和推论 13.1 已证明 $Q(2k,d)\le k^d$。取 $k=2$ 即本题所需上界。原文随后把全维等号列为猜想 3，表 8 列出维数 4、5、6、7 的最优值 16、32、64、128。Kunt 的[会议论文](https://arxiv.org/abs/2410.17873) 研究整数规划求解。
* [OpenAlex 对原论文所列的引用](https://api.openalex.org/works?filter=cites:W4407278403) 返回 4 条，[对 Kunt 长文所列的引用](https://api.openalex.org/works?filter=cites:W4399554214) 返回 6 条。相邻问题包括[多方格棋盘的复杂度](https://arxiv.org/abs/2607.24668)和[模棋盘的满放置条件](https://arxiv.org/abs/2611.14754)。两者的定理都与当前命题有不同的假设或目标。
* 在 [Left to Solve 公开搜索端点](https://lefttosolve.com/api/problems?q=queen) 查询 queen，返回的全部 27 个题名都未匹配本猜想。检索 Langlois 返回 1 个题名，non-attacking 返回 8 个，亦无匹配。公开目录可能漏收已有成果。
* 在线检索包含论文标题、作者名、猜想编号，以及 “side length 4”、 “4-dimensional”、“side four”、“hypercube”、“Cartesian product”、“Kunt”等关键词及其组合。另以 queen/chess/Langlois/Kunt 浏览以下 GitHub 仓库的文件名，返回的目录树均完整：[LuminaBench](https://github.com/LuminaBench/solved-conjectures)、[Horace-Maxwell](https://github.com/Horace-Maxwell/ai4math-results)、[wustep](https://github.com/wustep/maths)、[Google DeepMind](https://github.com/google-deepmind/formal-conjectures)。未找到能识别为该猜想证明的文件名。此项未作逐文件全文检索。

在上述范围内未找到涵盖所有维数的先前证明。本文给出的上下界证明可独立检验；公开优先权仍需另行核实。

**后续核实。** Caleshu 的环面棋盘笔记在 2026 年 11 月 29 日已公开使用循环移位和低维乘积两种方法，处理环面上边长 4 和 6 的问题。这削弱了就方法本身主张原创的理由。本文的简短论证是将已有的低维摆法和乘积原理用于普通边界的猜想 26，另提供全部维数的坐标构造。[先行笔记，固定版本](https://github.com/Caleshu/math-conjectures/blob/7e649546fc5da1c853dbfdb4688d4c768de56dbf/ResearchNotes/ModularQueensSmallBoards.md)
