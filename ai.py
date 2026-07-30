from records import get_records

def analyze():

    records = get_records()

    if len(records) == 0:
        return "目前沒有資料可以分析。"

    total = 0

    subject_total = {}

    for subject, minutes in records:

        total += minutes

        if subject not in subject_total:
            subject_total[subject] = 0

        subject_total[subject] += minutes

    weakest = min(subject_total, key=subject_total.get)

    report = "📊 AI 分析\n\n"

    report += f"總讀書時間：{total} 分鐘\n\n"

    for subject in subject_total:
        report += f"{subject}：{subject_total[subject]} 分鐘\n"

    report += f"\n建議優先加強：{weakest}"

    return report
def make_plan(goal, days_left, hours):

    minutes = hours * 60

    if days_left <= 30:
        level = "衝刺"
    elif days_left <= 100:
        level = "加強"
    else:
        level = "穩定"

    math = int(minutes * 0.30)
    english = int(minutes * 0.25)
    science = int(minutes * 0.20)
    social = int(minutes * 0.15)
    chinese = minutes - (
        math +
        english +
        science +
        social
    )

    plan = f"""
🎯 目標：{goal}

目前階段：{level}

今天建議：

📘 數學：{math} 分鐘
📗 英文：{english} 分鐘
📙 自然：{science} 分鐘
📕 社會：{social} 分鐘
📔 國文：{chinese} 分鐘

加油！
今天完成它！
"""

    return plan