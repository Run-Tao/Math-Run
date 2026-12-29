# 二元哥德巴赫的双零点相位和

此目录独立于上轮英文笔记。中文版正文及其编号对应 [XeLaTeX 源文件](Goldbach-zero-phase-cn.tex)。压缩包另附排好版的 PDF。先读第 4 页的模 6 检验，再读第 9 页的剩余小弧问题。第 12 页是切片系数的有理数证书，第 16 页专门说明相位符号。

## 运行环境与一次复核

参考环境为 Windows、Python 3.13.9、NumPy 2.3.5、SciPy 1.16.3 和 mpmath 1.3.0。画图可在另一个装有 ReportLab 4.4.10 的解释器中完成。无需联网，已附上 1,400 个正纵坐标。下面命令在本目录执行。

~~~powershell
python -B -m unittest -v
python -B verify.py --all-zeros
~~~

第二条包含第一条，另外在新的临时子目录中重做算术、零点和、整数卷积、单个有理角实验，比较五张表的每行每列。逐列比较要求绝对误差不超过 1e-9 或相对误差不超过 2e-10。最后清理它新建的临时目录。验证谱表时先检查严格递增，再以 32 位十进制工作精度核对所有存储位置的 Hardy Z 函数残差小于 1e-16。此检查不能证明根的完备性、单重性或 RH。

## 分开重算

~~~powershell
python -B slices.py
python -B phase.py --first 300 --last 462 --out replay
python -B transfer.py --folder replay
python -B rational.py --first 300 --last 462 --out replay
python -B slices.py --csv replay/slices.csv
~~~

如要独立生成零点文件，建议先输出到新文件以保留原表。

~~~powershell
python -B make_zeros.py --count 1400 --workers 4 --out replay-zeros.txt
python -B phase.py --zeros replay-zeros.txt --out replay
~~~

计算更大的 N 时必须先生成足够多的正纵坐标。程序检查文件末项与首项之和能否覆盖最大的纵坐标和。每个文件都需要从第一个正零点开始且按序完整。默认程序在内存中保存半个零点对矩阵，所需内存随纵坐标数的平方增长。若调整 c 或 N 范围，注意核的支集、正负半轴分离及积分阶数，特殊的数值范围也需相应更改测试。

## 结果与含义

| 文件 | 行数 | 主要内容 |
|---|---:|---|
| [slices.csv](slices.csv) | 20 | 浮点求值的二阶矩二次型 B_p(R)/p 和来稿原常数。严格上界由 slices.py 单独做有理数运算。 |
| [phase.csv](phase.csv) | 163 | 直接的有序冯·曼戈尔特卷积 R，切比雪夫函数 psi，同号有序双和 Z，逐对取模总量 absolute。centered_error 为 (R-2psi+N-Z)/N。 |
| [bands.csv](bands.csv) | 2,119 | 对称的正负 pi 窗各半权。normalized 为 (-1)^N Zpi/N。profile 为第 7 页的极限曲线。 |
| [transfer.csv](transfer.csv) | 2,119 | 第 15 页的算术对照。arithmetic 等于 untwisted 减 odd_correction。transfer_error 为归一化的谱侧减有限算术侧。 |
| [rational.csv](rational.csv) | 1,467 | 第 16 页。每个正角单独取一次，real 和 imag 是除以 N 并消去 exp(+i theta N) 后的复数分量。theory 列给极限，arithmetic 列给有限整数卷积。 |

### 使用公式时的细节

- 上述五张表记录整段参数范围，正文图 1 只画出 396 至 432 的 37 个整数。
- 正频率的零点对按有序下标计数。程序在上三角对不同下标赋两倍权。全窗再取两倍实部。单个正中心保留复数。半权正负 pi 窗只取实部。
- 使用弧度，正号 Fourier 变换。整数核作用在 m-N 上，因此谱积分中出现 S(-alpha)^2 exp(+i N alpha)。非对称窗口的测试同时检查正确方向和故意换错的方向。
- 观察到的有限拟合及高精度残差只提供数值诊断。正文中对所有 N 的定理依赖写明的解析输入。特别是 O(N^(5/6+epsilon)) 衡量主弧移除和变换误差，不能用来界定小弧余项。
- [slices.py](slices.py) 仅使用标准库。有限段没有浮点舍入误差，尾部使用 [Ramaré 的 Theorem 1.2](https://ramare-olivier.github.io/Maths/mcom2914.pdf)。打印出的十进制读数是近似值。
- [test_research.py](test_research.py) 包含 17 个测试。部分测试用当前默认 CSV 参数的固定值回归，独立检查使用直接有序高精度 Beta 比值、有限同余计数、数值积分、加零离散 Fourier 反演及按最大公约数划分的投影。
- 没有运行 Lean，也没有独立审计外部的形式化工程。文献和本文的推导在第 18 页分列。

## 重新排版

需要 XeLaTeX、ctex、Fandol 字体、TeX Gyre 和 ReportLab 自带的 Vera 字体。plot.py 只依赖标准库和 ReportLab，读取目录内默认 phase.csv 与 transfer.csv。

~~~powershell
python -B plot.py
xelatex -interaction=nonstopmode -halt-on-error -file-line-error -output-directory=tmp/pdfs Goldbach-zero-phase-cn.tex
xelatex -interaction=nonstopmode -halt-on-error -file-line-error -output-directory=tmp/pdfs Goldbach-zero-phase-cn.tex
pdftoppm -scale-to 870 -png tmp/pdfs/Goldbach-zero-phase-cn.pdf tmp/pdfs/page
~~~

plot.py 创建暂存目录。正文的数表为静态值。替换输入参数后须同时更新正文数字与阈值，不能用修改后的结果无提示地重绘原稿。
