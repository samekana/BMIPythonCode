from typing import Tuple

# ===== 常量集中管理 =====
MIN_HEIGHT_M, MAX_HEIGHT_M = 0.5, 3.0       # 合理人类身高范围（米）
MIN_HEIGHT_CM, MAX_HEIGHT_CM = 50, 300      # 合理人类身高范围（厘米）
MIN_WEIGHT_KG, MAX_WEIGHT_KG = 20, 400      # 合理人类体重范围（公斤）

# WHO 标准
WHO_THRESHOLDS = [
    (18.5, "过轻"),
    (25.0, "正常"),
    (30.0, "超重"),
    (float("inf"), "肥胖"),
]

def classify_bmi(bmi: float) -> str:
    for limit, label in WHO_THRESHOLDS:
        if bmi < limit:
            return label
    return "未知"

def parse_height_to_meters(raw: str) -> float:
    """
    支持输入：
      - '175cm' / '175 CM'
      - '1.75m' / '1.75 M'
      - '175'（无单位时：>100 视为 cm，否则视为 m）
    并做合理范围校验。
    """
    s = raw.strip().lower().replace(" ", "")
    if s.endswith("cm"):
        val = float(s[:-2])
        if not (MIN_HEIGHT_CM <= val <= MAX_HEIGHT_CM):
            raise ValueError(f"身高应在 {MIN_HEIGHT_CM}–{MAX_HEIGHT_CM} cm")
        return val / 100
    elif s.endswith("m"):
        val = float(s[:-1])
        if not (MIN_HEIGHT_M <= val <= MAX_HEIGHT_M):
            raise ValueError(f"身高应在 {MIN_HEIGHT_M}–{MAX_HEIGHT_M} m")
        return val
    else:
        # 无单位：按数值猜测
        val = float(s)
        if val > 100:
            if not (MIN_HEIGHT_CM <= val <= MAX_HEIGHT_CM):
                raise ValueError(f"身高应在 {MIN_HEIGHT_CM}–{MAX_HEIGHT_CM} cm")
            return val / 100
        else:
            if not (MIN_HEIGHT_M <= val <= MAX_HEIGHT_M):
                raise ValueError(f"身高应在 {MIN_HEIGHT_M}–{MAX_HEIGHT_M} m")
            return val

def read_float(prompt: str, min_val: float, max_val: float) -> float:
    while True:
        try:
            v = float(input(prompt))
            if not (min_val <= v <= max_val):
                print(f"❌ 请输入 {min_val}–{max_val} 范围内的数字。")
                continue
            return v
        except ValueError:
            print("❌ 请输入数字。")

def read_inputs() -> Tuple[float, float]:
    # 身高允许带单位字符串，单独处理
    while True:
        try:
            h_raw = input("请输入身高（示例：175cm / 1.75m / 175）：")
            height_m = parse_height_to_meters(h_raw)
            break
        except ValueError as e:
            print("❌", e)

    weight = read_float(f"请输入体重(kg)，{MIN_WEIGHT_KG}–{MAX_WEIGHT_KG}：",
                        MIN_WEIGHT_KG, MAX_WEIGHT_KG)
    return height_m, weight

def calc_bmi(height_m: float, weight_kg: float) -> float:
    return round(weight_kg / (height_m ** 2), 2)

def process():
    height_m, weight = read_inputs()
    bmi = calc_bmi(height_m, weight)

    print(f"height : {height_m:.2f} m")
    print(f"weight : {weight:.1f} kg")
    print(f"your BMI is {bmi:.2f}")

    if bmi < 18.5:
        print("you are underweight")
    elif 18.5 <= bmi < 25:
        print("you are normal")
    elif 25 <= bmi < 30:
        print("you are overweight")
    else:
        print("you are obese")

if __name__ == "__main__":
    process()

# def read():
#     while True:
#         try:
#             height = float(input("write your height: cm|m"))
#             if height<=0 or height>300:
#                 print("wrong information!")
#                 continue
#             else:
#                 break
#         except ValueError:
#             print("wrong input!")
#             continue
#     while True:
#         try:
#             weight = float(input("write your weight: kg"))
#             if weight<=0 or weight>200:
#                 print("wrong information!")
#                 continue
#             else:
#                 break
#         except ValueError:
#             print("wrong input!")
#             continue
#     return height,weight
#
# def process():
#     height,weight = read()
#     if height > 3:
#         height /= 100
#     bmi = weight / (height ** 2)
#     print(f"height :{height}m")
#     print(f"weight :{weight}kg")
#     print(f"your BMI is {bmi}")
#     if bmi < 18.5:
#         print("you are too light")
#     elif bmi >= 18.5 and bmi < 25:
#         print("you are normal")
#     elif bmi >= 25 and bmi < 30:
#         print("you are overweight")
#     else:
#         print("you are obese/fat")
#
# if __name__ == '__main__':
#     process()

