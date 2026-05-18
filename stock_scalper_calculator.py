import tkinter as tk
from tkinter import ttk, messagebox


class StockRangeCalculatorApp:
    def __init__(self, root: tk.Tk) -> None:
        self.root = root
        self.root.title("단타용 주가 계산기 (+5% ~ -5%)")
        self.root.geometry("420x520")
        self.root.resizable(False, False)

        self._build_ui()

    def _build_ui(self) -> None:
        container = ttk.Frame(self.root, padding=16)
        container.pack(fill="both", expand=True)

        title = ttk.Label(
            container,
            text="구매 금액 기준 +5% ~ -5% 가격 계산",
            font=("맑은 고딕", 12, "bold"),
        )
        title.pack(anchor="w", pady=(0, 10))

        input_row = ttk.Frame(container)
        input_row.pack(fill="x")

        ttk.Label(input_row, text="구매 금액(원):").pack(side="left")
        self.amount_var = tk.StringVar()
        self.amount_entry = ttk.Entry(input_row, textvariable=self.amount_var, width=22)
        self.amount_entry.pack(side="left", padx=8)
        self.amount_entry.focus()

        ttk.Button(input_row, text="계산", command=self.calculate).pack(side="left")

        self.base_label_var = tk.StringVar(value="기준 금액: -")
        ttk.Label(container, textvariable=self.base_label_var, font=("맑은 고딕", 10)).pack(
            anchor="w", pady=(10, 6)
        )

        columns = ("percent", "price")
        self.tree = ttk.Treeview(container, columns=columns, show="headings", height=11)
        self.tree.heading("percent", text="변동률")
        self.tree.heading("price", text="목표 금액(원)")
        self.tree.column("percent", width=110, anchor="center")
        self.tree.column("price", width=250, anchor="e")
        self.tree.pack(fill="both", expand=True)

        ttk.Label(
            container,
            text="※ 1% 단위로 +5%부터 -5%까지 계산됩니다.",
            foreground="#555555",
        ).pack(anchor="w", pady=(8, 0))

    def calculate(self) -> None:
        raw_value = self.amount_var.get().replace(",", "").strip()
        if not raw_value:
            messagebox.showwarning("입력 필요", "구매 금액을 입력해주세요.")
            return

        try:
            amount = float(raw_value)
        except ValueError:
            messagebox.showerror("입력 오류", "숫자만 입력해주세요. 예: 100000")
            return

        if amount <= 0:
            messagebox.showerror("입력 오류", "0보다 큰 금액을 입력해주세요.")
            return

        self.base_label_var.set(f"기준 금액: {amount:,.2f}원")

        for row_id in self.tree.get_children():
            self.tree.delete(row_id)

        for percent in range(5, -6, -1):
            target_price = amount * (1 + percent / 100)
            sign = "+" if percent > 0 else ""
            percent_text = f"{sign}{percent}%"
            self.tree.insert("", "end", values=(percent_text, f"{target_price:,.2f}"))


def run() -> None:
    root = tk.Tk()
    app = StockRangeCalculatorApp(root)
    root.mainloop()


if __name__ == "__main__":
    run()
