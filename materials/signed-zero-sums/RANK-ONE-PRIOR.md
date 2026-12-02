# 一个二元坐标的带符号零和问题：已有完整解

在有限交换群中依次取若干元素，允许重复。对其中若干项各选正号或负号；如果非空选择的和是群的零元，就称找到了带符号零和。记 $D_\pm(G)$ 为保证能找到这种选择的最小序列长度。一个没有这种选择的序列恰好有互不相同的全部子集和，常称为 dissociated。因此相关文献若记最大可取长度为 $d(G)$，就有 $D_\pm(G)=d(G)+1$。

对 $G=C_2\oplus C_3^r$，令 $t$ 为满足 $(3^t-1)/2-t\le r$ 的最大正整数。则 $D_\pm(G)=r+t+1$。Marchan、Ordaz 和 Schmid 在第 6.1 节列出的 $C_3^3\oplus C_6$ 对应 $r=4$，答案为 7。2014 年 Baginski 在 Graz 报告了 Fairfield 小组的研究，给出至 $r=10$ 的值，并明确提出相同的一般公式。Perez-Lavin 的 2021 年博士论文也研究了相同问题和偶长度版本。[2014 年原论文第 6.1 节](https://arxiv.org/pdf/1308.3316#page=17) · [Graz 报告](https://imsc.uni-graz.at/ideals2014/slides/baginski.pdf) · [Perez-Lavin 论文](https://doi.org/10.13023/etd.2021.059)

**查重结论。** 我们独立推到了这个公式和一个证明。用“dissociated set”和“ternary simplex code”查证时，找到了已经公开的全体 $r$ 的同一证明。该笔记在 *An exact torsion model* 一节的公式 (3) 给出 $d(G)$，使用互补射影关联矩阵的模二正交关系建立上界，再用三元单纯形码达到上界。这与我们推导的关键两步一致。因此全族的公式和证明均列为重复发现。该来源是一份公开研究笔记，查重只需确认它已有可读证明。[公开全族证明，公式 (3)](https://erdosproblems.ai/wiki/research/erdos_963/finite_group_observations)
