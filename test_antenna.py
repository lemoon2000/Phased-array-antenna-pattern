import numpy as np
from antenna_pattern import PhasedArrayAntenna

antenna = PhasedArrayAntenna(nx=44, ny=34)

print("天线方向图分析 - 验证卫星角度对应的增益")
print("="*70)

main_gain = antenna.calculate_gain_db(0, 0, 0, 0)
print(f"主瓣增益: {main_gain:.2f} dB\n")

angles = [
    ("卫星1", 0, 0),
    ("卫星2", 16.75, 0),
    ("卫星3", -8.56, 14.61),
    ("卫星4", -8.56, -14.61),
]

for name, az, el in angles:
    gain = antenna.calculate_gain_db(el, az, 0, 0)
    loss = main_gain - gain
    print(f"{name}: Az={az:7.2f}°, El={el:7.2f}°")
    print(f"  增益: {gain:.2f} dB, 相对主瓣损失: {loss:.2f} dB\n")

print("\n水平方向图旁瓣分析 (El=0°):")
print("-"*70)
for az in [0, 5, 10, 15, 16.75, 20, 25]:
    gain = antenna.calculate_gain_db(0, az, 0, 0)
    loss = main_gain - gain
    print(f"  Az={az:6.2f}°: 增益={gain:7.2f} dB, 损失={loss:7.2f} dB")
