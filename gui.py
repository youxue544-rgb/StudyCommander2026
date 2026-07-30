import tkinter as tk
from tkinter import messagebox, simpledialog

from database import create_table
from records import (
    add_record,
    get_records,
    update_record,
    delete_record
)
from ai import analyze, make_plan

# 建立資料表
create_table()


# -----------------------
# 功能
# -----------------------

def save_record():
    subject = subject_entry.get().strip()

    if subject == "":
        messagebox.showerror("錯誤", "請輸入科目")
        return

    try:
        minutes = int(minutes_entry.get())
    except ValueError:
        messagebox.showerror("錯誤", "分鐘必須是數字")
        return

    add_record(subject, minutes)

    messagebox.showinfo("成功", "讀書紀錄已新增！")

    subject_entry.delete(0, tk.END)
    minutes_entry.delete(0, tk.END)


def show_records():
    text.delete("1.0", tk.END)

    records = get_records()

    if len(records) == 0:
        text.insert(tk.END, "目前沒有任何紀錄")
        return

    total = 0

    text.insert(tk.END, "===== Study Commander =====\n\n")

    for subject, minutes in records:
        text.insert(
            tk.END,
            f"{subject:<8}{minutes} 分鐘\n"
        )

        total += minutes

    text.insert(
        tk.END,
        f"\n-----------------------\n"
    )

    text.insert(
        tk.END,
        f"總共：{total} 分鐘"
    )


def ai_report():
    result = analyze()
    messagebox.showinfo("🤖 AI 分析", result)

def study_plan():

    goal = simpledialog.askstring(
        "AI",
        "你的目標高中："
    )

    if goal is None:
        return

    days = simpledialog.askinteger(
        "AI",
        "距離考試還有幾天？"
    )

    if days is None:
        return

    hours = simpledialog.askinteger(
        "AI",
        "今天可以讀幾小時？"
    )

    if hours is None:
        return

    result = make_plan(goal, days, hours)

    messagebox.showinfo(
        "AI 讀書計畫",
        result
    )
def delete_selected():

    subject = subject_entry.get().strip()

    if subject == "":
        messagebox.showerror("錯誤", "請輸入科目")
        return

    try:
        minutes = int(minutes_entry.get())
    except ValueError:
        messagebox.showerror("錯誤", "分鐘必須是數字")
        return

    delete_record(subject, minutes)

    messagebox.showinfo("成功", "紀錄已刪除")

    subject_entry.delete(0, tk.END)
    minutes_entry.delete(0, tk.END)


def edit_record():
    old_subject = subject_entry.get().strip()

    if old_subject == "":
        messagebox.showerror("錯誤", "請輸入原本的科目")
        return

    try:
        old_minutes = int(minutes_entry.get())
    except ValueError:
        messagebox.showerror("錯誤", "分鐘必須是數字")
        return

    new_subject = simpledialog.askstring("修改", "新的科目：")

    if new_subject is None:
        return

    new_minutes = simpledialog.askinteger("修改", "新的分鐘數：")

    if new_minutes is None:
        return

    update_record(
        old_subject,
        old_minutes,
        new_subject,
        new_minutes
    )

    messagebox.showinfo("成功", "修改完成！")


# -----------------------
# 建立視窗
# -----------------------

window = tk.Tk()
window.title("Study Commander")
window.geometry("700x600")

title = tk.Label(
    window,
    text="Study Commander",
    font=("Arial", 28)
)
title.pack(pady=20)

tk.Label(
    window,
    text="科目"
).pack()

subject_entry = tk.Entry(
    window,
    width=30
)
subject_entry.pack()

tk.Label(
    window,
    text="分鐘"
).pack()

minutes_entry = tk.Entry(
    window,
    width=30
)
minutes_entry.pack()

# -----------------------
# 按鈕
# -----------------------

tk.Button(
    window,
    text="➕ 新增讀書紀錄",
    command=save_record,
    width=20
).pack(pady=5)

tk.Button(
    window,
    text="📖 查看紀錄",
    command=show_records,
    width=20
).pack(pady=5)

tk.Button(
    window,
    text="✏️ 修改紀錄",
    command=edit_record,
    width=20
).pack(pady=5)

tk.Button(
    window,
    text="🗑️ 刪除紀錄",
    command=delete_selected,
    width=20
).pack(pady=5)

tk.Button(
    window,
    text="📝 AI 安排讀書計畫",
    command=study_plan,
    width=20
).pack(pady=5)

# -----------------------
# 顯示區
# -----------------------

text = tk.Text(
    window,
    width=60,
    height=15
)
text.pack(pady=20)

window.mainloop()