# THK 公开算例交叉核对

验证日期：2026-12-14。取自 [THK 滚珠丝杠产品资料](https://www.thk.com/us/en/products/ball_screw/) 中两个**不同**的公开例子。它们只用来核对计算，不是本项目的实测、外部使用记录或 THK 认可。

| 项目 | 公开条件 | 厂家参考 | 工具结果 |
|---|---|---:|---:|
| 转速换算 | WTF3060，线速度 2 m/s、导程 60 mm/转 | 2,000 rpm | 2,000.00 rpm |
| 稳态外载扭矩 | 滚动导轨例：轴向阻力 14.7 N、导程 10 mm/转、效率 0.96 | [24.4 N·mm（已取整）](https://www.thk.com/us/assets/images/products/ball_screw_en_img_f15.jpg) | 24.37 N·mm，按同一精度为 24.4 N·mm |

复核命令（在仓库根目录运行）：

```sh
python3 -m unittest -v
python3 sizing.py --speed 2000 --lead 60 --force 0 --efficiency 1
python3 sizing.py --speed 0 --lead 10 --force 14.7 --efficiency 0.96
```

第一条工具命令只看转速，载荷和效率是占位值，不取其扭矩输出；第二条只看扭矩，速度是占位值。命令行在 N·m 栏保留三位小数，因此第二例显示 0.024 N·m；自动测试使用内部值换算为 N·mm 再比较。公开例子的运行转速不作为型号允许转速，也不据此判断适用性。
