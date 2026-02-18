# Boids Simulation - Craig Reynolds Model

这是一个基于克雷格·雷诺兹（Craig Reynolds）1986年提出的Boids模型的鸟群集体飞行模拟程序。

## 三大核心原则

1. **分离（Separation）**
   - 避免与邻近的同伴过于接近，防止碰撞
   - 当一只鸟距离同伴太近时，会调整方向远离，保持最小安全距离

2. **对齐（Alignment）**
   - 飞行方向与邻近同伴的平均方向保持一致
   - 每只鸟会逐渐调整自己的飞行角度，与周围鸟群的总体方向同步

3. **凝聚（Cohesion）**
   - 向邻近同伴的平均位置靠拢，保持群体不分散
   - 每只鸟会感知周围同伴的中心位置，并缓慢向该中心靠拢

## 安装依赖

```bash
pip install -r requirements.txt
```

## 运行程序

```bash
python boids_simulation.py
```

## 控制参数

程序右侧提供了控制面板，可以调整以下参数：

- **Bird Count**: 鸟的数量（10-200）
- **Max Speed**: 最大飞行速度（1.0-10.0）
- **Max Force**: 最大转向力（0.01-0.5）
- **Separation Weight**: 分离权重（0.0-5.0）- 控制避免碰撞的强度
- **Alignment Weight**: 对齐权重（0.0-5.0）- 控制方向一致的强度
- **Cohesion Weight**: 凝聚权重（0.0-5.0）- 控制群体聚集的强度
- **Perception Radius**: 感知半径（20-100）- 鸟能感知到的同伴距离
- **Separation Radius**: 分离半径（10-50）- 触发分离行为的最小距离

## 操作说明

- **Apply**: 应用当前参数设置
- **Reset**: 重置所有鸟的位置和速度

## 特性

- 实时图形动画显示
- 鸟群遇到边界会自动转向
- 可调整的多个控制参数
- 流畅的60FPS动画效果
