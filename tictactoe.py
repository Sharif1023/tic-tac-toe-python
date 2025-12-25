import tkinter as tk
from tkinter import messagebox


class TicTacToe:
    def __init__(self, root):
        self.root = root
        self.root.title("Tic Tac Toe")
        self.root.resizable(False, False)
        self.root.configure(bg="#0b1220")  # dark background

        # ---------- Theme ----------
        self.COL_BG = "#0b1220"
        self.COL_PANEL = "#111a2e"
        self.COL_TEXT = "#e5e7eb"
        self.COL_MUTED = "#9ca3af"
        self.COL_X = "#60a5fa"      # blue
        self.COL_O = "#fb7185"      # pink
        self.COL_BTN = "#0f1a33"
        self.COL_BTN_HOVER = "#16234a"
        self.COL_WIN = "#22c55e"    # green
        self.COL_DRAW = "#f59e0b"   # amber
        self.FONT_TITLE = ("Segoe UI", 18, "bold")
        self.FONT_STATUS = ("Segoe UI", 12, "bold")
        self.FONT_SCORE = ("Segoe UI", 11, "bold")
        self.FONT_BTN = ("Segoe UI", 26, "bold")

        # ---------- State ----------
        self.current_player = "X"
        self.board = [""] * 9
        self.game_over = False

        # Scoreboard
        self.score_x = 0
        self.score_o = 0
        self.score_draw = 0

        # ---------- Layout ----------
        self.header = tk.Frame(root, bg=self.COL_BG, padx=14, pady=12)
        self.header.grid(row=0, column=0, sticky="ew")

        self.title_label = tk.Label(
            self.header,
            text="Tic Tac Toe",
            font=self.FONT_TITLE,
            bg=self.COL_BG,
            fg=self.COL_TEXT
        )
        self.title_label.grid(row=0, column=0, sticky="w")

        self.turn_badge = tk.Label(
            self.header,
            text="Turn: X",
            font=self.FONT_STATUS,
            bg=self.COL_PANEL,
            fg=self.COL_TEXT,
            padx=10,
            pady=6
        )
        self.turn_badge.grid(row=0, column=1, sticky="e", padx=(10, 0))

        self.header.grid_columnconfigure(0, weight=1)
        self.header.grid_columnconfigure(1, weight=1)

        # Scoreboard panel
        self.score_panel = tk.Frame(root, bg=self.COL_BG, padx=14, pady=0)
        self.score_panel.grid(row=1, column=0, sticky="ew")

        self.score_x_label = tk.Label(
            self.score_panel, text="X: 0",
            font=self.FONT_SCORE, bg=self.COL_BG, fg=self.COL_X
        )
        self.score_o_label = tk.Label(
            self.score_panel, text="O: 0",
            font=self.FONT_SCORE, bg=self.COL_BG, fg=self.COL_O
        )
        self.score_d_label = tk.Label(
            self.score_panel, text="Draw: 0",
            font=self.FONT_SCORE, bg=self.COL_BG, fg=self.COL_DRAW
        )

        self.score_x_label.grid(row=0, column=0, sticky="w")
        self.score_o_label.grid(row=0, column=1)
        self.score_d_label.grid(row=0, column=2, sticky="e")
        self.score_panel.grid_columnconfigure(0, weight=1)
        self.score_panel.grid_columnconfigure(1, weight=1)
        self.score_panel.grid_columnconfigure(2, weight=1)

        # Board container
        self.board_frame = tk.Frame(root, bg=self.COL_BG, padx=14, pady=14)
        self.board_frame.grid(row=2, column=0)

        # Buttons (3x3)
        self.buttons = []
        for i in range(9):
            btn = tk.Button(
                self.board_frame,
                text="",
                font=self.FONT_BTN,
                width=4,
                height=2,
                bg=self.COL_BTN,
                fg=self.COL_TEXT,
                activebackground=self.COL_BTN_HOVER,
                activeforeground=self.COL_TEXT,
                bd=0,
                relief="flat",
                cursor="hand2",
                command=lambda idx=i: self.on_click(idx)
            )
            btn.grid(row=i // 3, column=i % 3, padx=6, pady=6, ipadx=4, ipady=4)

            # Hover effect
            btn.bind("<Enter>", lambda e, b=btn: self.on_hover(b, True))
            btn.bind("<Leave>", lambda e, b=btn: self.on_hover(b, False))

            self.buttons.append(btn)

        # Footer controls
        self.footer = tk.Frame(root, bg=self.COL_BG, padx=14, pady=12)
        self.footer.grid(row=3, column=0, sticky="ew")

        self.reset_btn = tk.Button(
            self.footer,
            text="Reset Round",
            font=("Segoe UI", 11, "bold"),
            bg=self.COL_PANEL,
            fg=self.COL_TEXT,
            activebackground=self.COL_BTN_HOVER,
            activeforeground=self.COL_TEXT,
            bd=0,
            padx=12,
            pady=8,
            cursor="hand2",
            command=self.reset_round
        )
        self.reset_btn.grid(row=0, column=0, sticky="w")

        self.reset_all_btn = tk.Button(
            self.footer,
            text="Reset Score",
            font=("Segoe UI", 11, "bold"),
            bg="#2a1430",
            fg=self.COL_TEXT,
            activebackground="#3a1c43",
            activeforeground=self.COL_TEXT,
            bd=0,
            padx=12,
            pady=8,
            cursor="hand2",
            command=self.reset_all
        )
        self.reset_all_btn.grid(row=0, column=1, sticky="e")

        self.footer.grid_columnconfigure(0, weight=1)
        self.footer.grid_columnconfigure(1, weight=1)

        self.update_turn_badge()

    # ---------------- UI helpers ----------------
    def on_hover(self, btn, is_enter):
        if self.game_over:
            return
        # hover only if empty cell
        if btn["text"] == "":
            btn.configure(bg=self.COL_BTN_HOVER if is_enter else self.COL_BTN)

    def update_turn_badge(self):
        if self.current_player == "X":
            self.turn_badge.config(text="Turn: X", bg=self.COL_PANEL, fg=self.COL_X)
        else:
            self.turn_badge.config(text="Turn: O", bg=self.COL_PANEL, fg=self.COL_O)

    def update_scoreboard(self):
        self.score_x_label.config(text=f"X: {self.score_x}")
        self.score_o_label.config(text=f"O: {self.score_o}")
        self.score_d_label.config(text=f"Draw: {self.score_draw}")

    def set_button_symbol_style(self, idx, symbol):
        if symbol == "X":
            self.buttons[idx].config(fg=self.COL_X)
        else:
            self.buttons[idx].config(fg=self.COL_O)

    # ---------------- Game logic ----------------
    def on_click(self, idx):
        if self.game_over:
            return
        if self.board[idx] != "":
            return

        self.board[idx] = self.current_player
        self.buttons[idx].config(text=self.current_player, bg=self.COL_BTN)  # lock cell bg
        self.set_button_symbol_style(idx, self.current_player)

        winner, win_line = self.check_winner()
        if winner:
            self.game_over = True
            self.highlight_winner(win_line)
            if winner == "X":
                self.score_x += 1
            else:
                self.score_o += 1
            self.update_scoreboard()
            messagebox.showinfo("Game Over", f"Player {winner} Won! 🎉")
            return

        if "" not in self.board:
            self.game_over = True
            self.score_draw += 1
            self.update_scoreboard()
            self.turn_badge.config(text="Draw 🤝", fg=self.COL_DRAW)
            messagebox.showinfo("Game Over", "It's a Draw! 🤝")
            return

        # switch
        self.current_player = "O" if self.current_player == "X" else "X"
        self.update_turn_badge()

    def check_winner(self):
        wins = [
            (0, 1, 2), (3, 4, 5), (6, 7, 8),
            (0, 3, 6), (1, 4, 7), (2, 5, 8),
            (0, 4, 8), (2, 4, 6)
        ]
        for a, b, c in wins:
            if self.board[a] and self.board[a] == self.board[b] == self.board[c]:
                return self.board[a], (a, b, c)
        return None, None

    def highlight_winner(self, line):
        for i in range(9):
            self.buttons[i].config(bg=self.COL_BTN)  # reset
        for idx in line:
            self.buttons[idx].config(bg="#0f2a1a")  # winner background
        self.turn_badge.config(text="Winner 🎉", fg=self.COL_WIN)

    def reset_round(self):
        self.board = [""] * 9
        self.game_over = False
        self.current_player = "X"
        self.update_turn_badge()

        for btn in self.buttons:
            btn.config(text="", bg=self.COL_BTN, fg=self.COL_TEXT, relief="flat")

    def reset_all(self):
        self.reset_round()
        self.score_x = 0
        self.score_o = 0
        self.score_draw = 0
        self.update_scoreboard()


if __name__ == "__main__":
    root = tk.Tk()
    app = TicTacToe(root)
    root.mainloop()
