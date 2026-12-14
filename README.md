# 滚珠丝杠初筛计算器

用线速度、导程、轴向载荷和效率计算工作转速、稳态负载扭矩。可用已核实的型号转速上限做速度比较。仅依赖 Python 3 标准库。

## 教学示例（不是实测或具体型号）

```sh
python3 sizing.py --speed 300 --lead 10 --force 500 --efficiency 0.9
python3 -m unittest -v
```

输入依次为 mm/s、mm/转、N、无量纲效率。示例应输出 1800.00 rpm、0.884 N·m；未给上限时速度不判定。若已从对应型号目录核实上限，可加 `--max-rpm`。

## 同一工况下比较两个候选

```sh
python3 sizing.py --speed 300 --lead 10 --force 500 --efficiency 0.9 --max-rpm 1700 --compare-lead 20 --compare-max-rpm 950
```

这组教学假设得到：A（10 mm/转）需要 1,800 rpm、0.884 N·m；B（20 mm/转）需要 900 rpm、1.768 N·m。示例上限 1,700 / 950 rpm 仅为教学输入，不是型号参数。两组候选使用相同载荷和效率；不同效率请分别计算。每个候选独立比较其上限，未填就显示 `not checked`。未超速不等于型号通过。

## 使用边界

不计算寿命、屈曲、静载安全系数或电机峰值扭矩，不代替工程确认。稳态扭矩不含惯量、加速及预压。实际允许转速须结合临界转速、DN 和具体型号限制核对。参考：[THK 允许转速](https://www.thk.com/eu/en/products/ball_screw/selection/0007/)。

本项目仅包含自编代码和教学数据，不含公司或客户资料。代码按 [MIT 许可证](LICENSE) 发布。

## 指南、示例与反馈

- [从工况到初筛：参数、排查和结果判断](GUIDE.md)
- [初筛复核记录模板](REVIEW_TEMPLATE.md)
- [分步手算、预期输出与复跑测试](EXAMPLES.md)
- [如何提交可复现的反馈](CONTRIBUTING.md)
- [THK 公开算例核对](VALIDATION.md)
- [维护记录](MAINTENANCE.md)
