import os
import tkinter as tk
from tkinter import messagebox


class TicTacToe:
    def __init__(self, root):
        self.root = root
        self.root.title("Tic Tac Toe")

        # ✅ Allow resize (big/small screen)
        self.root.resizable(True, True)
        self.root.minsize(360, 520)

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

        self.root.configure(bg=self.COL_BG)

        # ---------- Icon (safe) ----------
        self.set_app_icon()

        # ---------- State ----------
        self.current_player = "X"
        self.board = [""] * 9
        self.game_over = False

        # Scoreboard
        self.score_x = 0
        self.score_o = 0
        self.score_draw = 0

        # ---------- Zoom (UI scale) ----------
        # 1.0 = medium, 0.85 = small, 1.15 = large
        self.zoom_levels = {"Small": 0.85, "Medium": 1.0, "Large": 1.15}
        self.zoom_name = tk.StringVar(value="Medium")
        self.zoom = self.zoom_levels[self.zoom_name.get()]

        # Base sizes (we scale these)
        self.base = {
            "title": 18,
            "status": 12,
            "score": 11,
            "btn": 26,
            "pad": 14,
            "gap": 6,
            "cell_w": 4,
            "cell_h": 2,
        }

        # ---------- Layout ----------
        self.header = tk.Frame(root, bg=self.COL_BG)
        self.header.grid(row=0, column=0, sticky="ew")
        self.header.grid_columnconfigure(0, weight=1)
        self.header.grid_columnconfigure(1, weight=1)

        self.title_label = tk.Label(
            self.header,
            text="Tic Tac Toe",
            bg=self.COL_BG,
            fg=self.COL_TEXT
        )
        self.title_label.grid(row=0, column=0, sticky="w")

        self.turn_badge = tk.Label(
            self.header,
            text="Turn: X",
            bg=self.COL_PANEL,
            fg=self.COL_TEXT
        )
        self.turn_badge.grid(row=0, column=1, sticky="e")

        # Scoreboard panel
        self.score_panel = tk.Frame(root, bg=self.COL_BG)
        self.score_panel.grid(row=1, column=0, sticky="ew")
        self.score_panel.grid_columnconfigure(0, weight=1)
        self.score_panel.grid_columnconfigure(1, weight=1)
        self.score_panel.grid_columnconfigure(2, weight=1)

        self.score_x_label = tk.Label(self.score_panel, text="X: 0", bg=self.COL_BG, fg=self.COL_X)
        self.score_o_label = tk.Label(self.score_panel, text="O: 0", bg=self.COL_BG, fg=self.COL_O)
        self.score_d_label = tk.Label(self.score_panel, text="Draw: 0", bg=self.COL_BG, fg=self.COL_DRAW)

        self.score_x_label.grid(row=0, column=0, sticky="w")
        self.score_o_label.grid(row=0, column=1)
        self.score_d_label.grid(row=0, column=2, sticky="e")

        # Board container
        self.board_frame = tk.Frame(root, bg=self.COL_BG)
        self.board_frame.grid(row=2, column=0, sticky="nsew")
        self.root.grid_rowconfigure(2, weight=1)
        self.root.grid_columnconfigure(0, weight=1)

        # Buttons (3x3)
        self.buttons = []
        for i in range(9):
            btn = tk.Button(
                self.board_frame,
                text="",
                bg=self.COL_BTN,
                fg=self.COL_TEXT,
                activebackground=self.COL_BTN_HOVER,
                activeforeground=self.COL_TEXT,
                bd=0,
                relief="flat",
                cursor="hand2",
                command=lambda idx=i: self.on_click(idx)
            )
            btn.grid(row=i // 3, column=i % 3, padx=6, pady=6, sticky="nsew")

            # Hover effect
            btn.bind("<Enter>", lambda e, b=btn: self.on_hover(b, True))
            btn.bind("<Leave>", lambda e, b=btn: self.on_hover(b, False))

            self.buttons.append(btn)

        for r in range(3):
            self.board_frame.grid_rowconfigure(r, weight=1)
        for c in range(3):
            self.board_frame.grid_columnconfigure(c, weight=1)

        # Footer controls
        self.footer = tk.Frame(root, bg=self.COL_BG)
        self.footer.grid(row=3, column=0, sticky="ew")
        self.footer.grid_columnconfigure(0, weight=1)
        self.footer.grid_columnconfigure(1, weight=1)
        self.footer.grid_columnconfigure(2, weight=1)

        self.reset_btn = tk.Button(
            self.footer,
            text="Reset Round",
            bg=self.COL_PANEL,
            fg=self.COL_TEXT,
            activebackground=self.COL_BTN_HOVER,
            activeforeground=self.COL_TEXT,
            bd=0,
            cursor="hand2",
            command=self.reset_round
        )
        self.reset_btn.grid(row=0, column=0, sticky="w")

        # ✅ Zoom dropdown (Small/Medium/Large)
        self.zoom_menu = tk.OptionMenu(self.footer, self.zoom_name, *self.zoom_levels.keys(), command=self.on_zoom_change)
        self.zoom_menu.config(bg=self.COL_PANEL, fg=self.COL_TEXT, bd=0, highlightthickness=0, activebackground=self.COL_BTN_HOVER)
        self.zoom_menu["menu"].config(bg=self.COL_PANEL, fg=self.COL_TEXT)
        self.zoom_menu.grid(row=0, column=1)

        self.reset_all_btn = tk.Button(
            self.footer,
            text="Reset Score",
            bg="#2a1430",
            fg=self.COL_TEXT,
            activebackground="#3a1c43",
            activeforeground=self.COL_TEXT,
            bd=0,
            cursor="hand2",
            command=self.reset_all
        )
        self.reset_all_btn.grid(row=0, column=2, sticky="e")

        # ✅ Fullscreen toggles
        self.root.bind("<F11>", self.toggle_fullscreen)
        self.root.bind("<Escape>", self.exit_fullscreen)

        # Apply sizing once
        self.apply_zoom()
        self.update_turn_badge()

    # ---------------- Icon handling ----------------
    def set_app_icon(self):
        """
        Place 'app.ico' (Windows) and/or 'app.png' (Linux/Mac) in the same folder as this .py.
        If not found, no error.
        """
        base_dir = os.path.dirname(os.path.abspath(__file__))

        ico_path = os.path.join(base_dir, "app.ico")
        png_path = os.path.join(base_dir, "app.png")

        # Windows: .ico
        if os.path.exists(ico_path):
            try:
                self.root.iconbitmap(ico_path)
                return
            except Exception:
                pass

        # Linux/Mac: .png (PhotoImage)
        if os.path.exists(png_path):
            try:
                self._icon_img = tk.PhotoImage(file=png_path)
                self.root.iconphoto(True, self._icon_img)
            except Exception:
                pass

    # ---------------- Fullscreen ----------------
    def toggle_fullscreen(self, event=None):
        self.root.attributes("-fullscreen", not self.root.attributes("-fullscreen"))

    def exit_fullscreen(self, event=None):
        self.root.attributes("-fullscreen", False)

    # ---------------- Zoom / Scaling ----------------
    def on_zoom_change(self, _=None):
        self.zoom = self.zoom_levels[self.zoom_name.get()]
        self.apply_zoom()

    def apply_zoom(self):
        # scale helper
        def s(v):
            return max(8, int(v * self.zoom))

        pad = s(self.base["pad"])
        gap = max(4, int(self.base["gap"] * self.zoom))

        font_title = ("Segoe UI", s(self.base["title"]), "bold")
        font_status = ("Segoe UI", s(self.base["status"]), "bold")
        font_score = ("Segoe UI", s(self.base["score"]), "bold")
        font_btn = ("Segoe UI", s(self.base["btn"]), "bold")
        font_footer = ("Segoe UI", s(11), "bold")

        # Header padding & fonts
        self.header.config(padx=pad, pady=s(12))
        self.title_label.config(font=font_title)
        self.turn_badge.config(font=font_status, padx=s(10), pady=s(6))

        # Score panel padding & fonts
        self.score_panel.config(padx=pad, pady=0)
        self.score_x_label.config(font=font_score)
        self.score_o_label.config(font=font_score)
        self.score_d_label.config(font=font_score)

        # Board padding
        self.board_frame.config(padx=pad, pady=pad)

        # Buttons sizing + grid gaps
        for i, btn in enumerate(self.buttons):
            btn.config(font=font_btn, width=max(3, int(self.base["cell_w"] * self.zoom)), height=max(1, int(self.base["cell_h"] * self.zoom)))
            btn.grid_configure(padx=gap, pady=gap)

        # Footer padding & buttons
        self.footer.config(padx=pad, pady=s(12))
        self.reset_btn.config(font=font_footer, padx=s(12), pady=s(8))
        self.reset_all_btn.config(font=font_footer, padx=s(12), pady=s(8))

        # OptionMenu style text (Tkinter option menu is limited, but ok)
        self.zoom_menu.config(font=font_footer, padx=s(10), pady=s(4))

    # ---------------- UI helpers ----------------
    def on_hover(self, btn, is_enter):
        if self.game_over:
            return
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
        self.buttons[idx].config(fg=self.COL_X if symbol == "X" else self.COL_O)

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
            self.buttons[i].config(bg=self.COL_BTN)
        for idx in line:
            self.buttons[idx].config(bg="#0f2a1a")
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
