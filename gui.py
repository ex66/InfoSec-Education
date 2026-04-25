import tkinter as tk
from tkinter import ttk, messagebox
import random

class InfoSecApp(tk.Tk):
    def __init__(self, conn):
        super().__init__()
        self.conn = conn
        self.title("Обучение ИБ (Стандарты ФСТЭК)")
        self.geometry("1050x680")
        
        self.is_dark_mode = False
        
        self.colors = {
            "light": {
                "bg": "#ffffff", "text": "#333333", "card": "#f4f6f7", "card_text": "#444444",
                "sidebar": "#2c3e50", "sidebar_text": "#ecf0f1", "sidebar_btn": "#34495e",
                "accent": "#2980b9", "success": "#27ae60", "error": "#c0392b"
            },
            "dark": {
                "bg": "#1e1e1e", "text": "#f5f6fa", "card": "#2d3436", "card_text": "#dcdde1",
                "sidebar": "#111111", "sidebar_text": "#ecf0f1", "sidebar_btn": "#222222",
                "accent": "#3498db", "success": "#2ecc71", "error": "#ff7675"
            }
        }

        self.current_page = self.show_welcome 
        self.sidebar = None
        self.main_frame = tk.Frame(self)
        self.main_frame.pack(side=tk.RIGHT, fill=tk.BOTH, expand=True)

        self.apply_theme()

    def toggle_theme(self):
        self.is_dark_mode = not self.is_dark_mode
        self.apply_theme()

    def apply_theme(self):
        c = self.colors["dark" if self.is_dark_mode else "light"]
        self.configure(bg=c["bg"])
        self.main_frame.configure(bg=c["bg"])

        style = ttk.Style()
        style.theme_use('clam')
        style.configure("TButton", padding=8, font=('Segoe UI', 11))
        
        style.configure("Header.TLabel", font=('Segoe UI', 20, 'bold'), background=c["bg"], foreground=c["text"])
        style.configure("SubHeader.TLabel", font=('Segoe UI', 14, 'bold'), background=c["bg"], foreground=c["text"])
        style.configure("Info.TLabel", font=('Segoe UI', 12), background=c["bg"], foreground=c["text"])
        style.configure("Success.TLabel", font=('Segoe UI', 12, 'bold'), background=c["bg"], foreground=c["success"])
        style.configure("Error.TLabel", font=('Segoe UI', 12, 'bold'), background=c["bg"], foreground=c["error"])
        
        style.configure("Treeview", background=c["card"], foreground=c["text"], fieldbackground=c["card"])
        style.configure("Treeview.Heading", background=c["sidebar_btn"], foreground=c["sidebar_text"])

        self.create_sidebar()
        self.current_page() 

    def create_sidebar(self):
        if self.sidebar:
            self.sidebar.destroy()
            
        c = self.colors["dark" if self.is_dark_mode else "light"]
        self.sidebar = tk.Frame(self, bg=c["sidebar"], width=230)
        self.sidebar.pack(side=tk.LEFT, fill=tk.Y)

        tk.Label(self.sidebar, text="InfoSec App", fg=c["sidebar_text"], bg=c["sidebar"], font=('Segoe UI', 16, 'bold'), pady=20).pack()

        buttons = [
            ("Главная страница", self.show_welcome),
            ("Обучение (ФСТЭК)", self.show_threats_module),
            ("Интерактивные сценарии", self.show_scenarios_module),
            ("Тестирование знаний", self.show_testing_module),
            ("Статистика", self.show_statistics)
        ]

        for text, command in buttons:
            btn = tk.Button(self.sidebar, text=text, command=command, bg=c["sidebar_btn"], fg=c["sidebar_text"], 
                            font=('Segoe UI', 11), relief=tk.FLAT, pady=12, activebackground=c["accent"], 
                            activeforeground="white", anchor="w", padx=20)
            btn.pack(fill=tk.X, padx=5, pady=4)

        theme_text = "Включить светлую тему" if self.is_dark_mode else "Включить темную тему"
        theme_btn = tk.Button(self.sidebar, text=theme_text, command=self.toggle_theme, bg=c["sidebar"], fg=c["sidebar_text"], 
                              font=('Segoe UI', 10, 'italic'), relief=tk.FLAT, pady=10, activebackground=c["sidebar_btn"], anchor="w", padx=20)
        theme_btn.pack(side=tk.BOTTOM, fill=tk.X, padx=5, pady=10)

    def clear_main_frame(self):
        for widget in self.main_frame.winfo_children():
            widget.destroy()

    def show_welcome(self):
        self.current_page = self.show_welcome
        self.clear_main_frame()
        c = self.colors["dark" if self.is_dark_mode else "light"]

        main_container = tk.Frame(self.main_frame, bg=c["bg"], padx=30, pady=30)
        main_container.pack(fill=tk.BOTH, expand=True)

        ttk.Label(main_container, text="Добро пожаловать в InfoSec App", style="Header.TLabel").pack(pady=(0, 10), anchor="w")
        
        intro = "Данный программный комплекс разработан для интерактивного изучения основ информационной безопасности. Материалы базируются на официальном Банке Данных Угроз (БДУ) ФСТЭК России."
        ttk.Label(main_container, text=intro, style="Info.TLabel", justify=tk.LEFT, wraplength=700).pack(pady=(0, 25), anchor="w")

        ttk.Label(main_container, text="Разделы приложения:", style="SubHeader.TLabel").pack(pady=(10, 10), anchor="w")

        sections = [
            ("Обучение (ФСТЭК)", "Теоретическая база. Здесь собраны 11 основных классов угроз ИБ с подробными описаниями механизмов их реализации и методами защиты."),
            ("Интерактивные сценарии", "Практическая симуляция. Программа предложит вам реальные жизненные ситуации. Ваш выбор повлияет на исход и безопасность данных."),
            ("Тестирование знаний", "Проверка усвоенного материала. В случае ошибки приложение объяснит правило и укажет, какую тему стоит повторить."),
            ("Статистика", "Журнал успеваемости. Отслеживайте свой прогресс по всем пройденным тестам и сценариям.")
        ]

        for title, desc in sections:
            card = tk.Frame(main_container, bg=c["card"], padx=15, pady=10, bd=0)
            card.pack(fill=tk.X, pady=6)
            tk.Label(card, text=title, font=('Segoe UI', 12, 'bold'), bg=c["card"], fg=c["accent"]).pack(anchor="w")
            tk.Label(card, text=desc, font=('Segoe UI', 11), bg=c["card"], fg=c["card_text"], justify=tk.LEFT, wraplength=650).pack(anchor="w", pady=2)

    def show_threats_module(self):
        self.current_page = self.show_threats_module
        self.clear_main_frame()
        c = self.colors["dark" if self.is_dark_mode else "light"]

        main_container = tk.Frame(self.main_frame, bg=c["bg"], padx=30, pady=20)
        main_container.pack(fill=tk.BOTH, expand=True)

        ttk.Label(main_container, text="База знаний ФСТЭК", style="Header.TLabel").pack(pady=(0, 10), anchor="w")

        canvas = tk.Canvas(main_container, bg=c["bg"], highlightthickness=0)
        scrollbar = ttk.Scrollbar(main_container, orient="vertical", command=canvas.yview)
        scrollable_frame = tk.Frame(canvas, bg=c["bg"])

        scrollable_frame.bind("<Configure>", lambda e: canvas.configure(scrollregion=canvas.bbox("all")))
        canvas_window = canvas.create_window((0, 0), window=scrollable_frame, anchor="nw", width=canvas.winfo_reqwidth())
        canvas.configure(yscrollcommand=scrollbar.set)

        def configure_canvas(event): canvas.itemconfig(canvas_window, width=event.width)
        canvas.bind("<Configure>", configure_canvas)

        def _bind_mousewheel(event): canvas.bind_all("<MouseWheel>", lambda e: canvas.yview_scroll(int(-1*(e.delta/120)), "units"))
        def _unbind_mousewheel(event): canvas.unbind_all("<MouseWheel>")

        canvas.bind("<Enter>", _bind_mousewheel)
        canvas.bind("<Leave>", _unbind_mousewheel)

        canvas.pack(side="left", fill="both", expand=True)
        scrollbar.pack(side="right", fill="y")

        cursor = self.conn.cursor()
        cursor.execute("SELECT name, description, recommendations FROM Threat")
        for name, desc, rec in cursor.fetchall():
            frame = tk.Frame(scrollable_frame, bg=c["card"], bd=0, padx=20, pady=15)
            frame.pack(fill=tk.X, pady=8, padx=(0, 15))
            tk.Label(frame, text=name, font=('Segoe UI', 14, 'bold'), bg=c["card"], fg=c["error"]).pack(anchor="w", pady=(0, 5))
            tk.Label(frame, text=desc, font=('Segoe UI', 11), bg=c["card"], fg=c["text"], justify=tk.LEFT, wraplength=650).pack(anchor="w", pady=2)
            tk.Label(frame, text=f"Рекомендации по защите: {rec}", font=('Segoe UI', 11, 'bold'), fg=c["success"], bg=c["card"], justify=tk.LEFT, wraplength=650).pack(anchor="w", pady=(10, 0))

    def show_scenarios_module(self):
        self.current_page = self.show_scenarios_module
        self.clear_main_frame()
        c = self.colors["dark" if self.is_dark_mode else "light"]

        main_container = tk.Frame(self.main_frame, bg=c["bg"], padx=30, pady=30)
        main_container.pack(fill=tk.BOTH, expand=True)

        ttk.Label(main_container, text="Интерактивные сценарии", style="Header.TLabel").pack(pady=(0, 10), anchor="w")

        self.progress = ttk.Progressbar(main_container, orient="horizontal", length=500, mode="determinate")
        self.progress.pack(pady=10, anchor="w")

        cursor = self.conn.cursor()
        cursor.execute("SELECT threat_id, description, option_a, option_b, correct_option, explanation FROM Scenario")
        self.scenarios = cursor.fetchall()
        random.shuffle(self.scenarios)
        
        self.current_scen = 0
        self.correct_scen_count = 0
        self.scen_missed_threats = set()

        self.scen_card = tk.Frame(main_container, bg=c["card"], padx=20, pady=20, bd=0)
        self.scen_card.pack(fill=tk.X, pady=10)

        self.scen_desc_lbl = tk.Label(self.scen_card, text="", font=('Segoe UI', 14, 'bold'), bg=c["card"], fg=c["text"], justify=tk.LEFT, wraplength=600)
        self.scen_desc_lbl.pack(pady=10)

        self.btn_a = ttk.Button(self.scen_card, text="", command=lambda: self.check_scenario("A"))
        self.btn_a.pack(fill=tk.X, pady=8, padx=20)

        self.btn_b = ttk.Button(self.scen_card, text="", command=lambda: self.check_scenario("B"))
        self.btn_b.pack(fill=tk.X, pady=8, padx=20)

        self.scen_feedback = ttk.Label(self.scen_card, text="", style="Info.TLabel", wraplength=600)
        self.scen_feedback.pack(pady=15)

        self.btn_next_scen = ttk.Button(self.scen_card, text="Продолжить", command=self.load_next_scenario)
        self.load_next_scenario()

    def load_next_scenario(self):
        self.scen_feedback.config(text="")
        self.btn_next_scen.pack_forget()
        
        if self.current_scen < len(self.scenarios):
            self.progress['value'] = (self.current_scen / len(self.scenarios)) * 100
            tid, desc, opt_a, opt_b, correct, expl = self.scenarios[self.current_scen]
            self.curr_scen_threat_id = tid
            self.scen_desc_lbl.config(text=f"Ситуация {self.current_scen + 1}:\n{desc}")
            self.btn_a.config(text=f"А) {opt_a}", state=tk.NORMAL)
            self.btn_b.config(text=f"Б) {opt_b}", state=tk.NORMAL)
            self.correct_scenario_answer = correct
            self.current_explanation = expl
        else:
            self.progress['value'] = 100
            self.finish_scenarios()

    def check_scenario(self, user_choice):
        self.btn_a.config(state=tk.DISABLED)
        self.btn_b.config(state=tk.DISABLED)
        
        if user_choice == self.correct_scenario_answer:
            self.correct_scen_count += 1
            self.scen_feedback.config(text="Безопасный выбор! Отличное решение.", style="Success.TLabel")
        else:
            self.scen_missed_threats.add(self.curr_scen_threat_id)
            self.scen_feedback.config(text=f"Действие небезопасно! {self.current_explanation}", style="Error.TLabel")
        
        self.current_scen += 1
        self.btn_next_scen.pack(pady=10)

    def finish_scenarios(self):
        self.clear_main_frame()
        c = self.colors["dark" if self.is_dark_mode else "light"]
        main_container = tk.Frame(self.main_frame, bg=c["bg"], padx=30, pady=30)
        main_container.pack(fill=tk.BOTH, expand=True)

        score = int((self.correct_scen_count / len(self.scenarios)) * 100)
        ttk.Label(main_container, text="Симуляция завершена", style="Header.TLabel").pack(pady=20)
        
        ttk.Label(main_container, text=f"Счет безопасности: {score}%", font=('Segoe UI', 30, 'bold')).pack(pady=10)
        
        if self.scen_missed_threats:
            ttk.Label(main_container, text="Ваши решения выявили уязвимости в следующих областях:", style="SubHeader.TLabel").pack(pady=(20, 10))
            cursor = self.conn.cursor()
            for tid in self.scen_missed_threats:
                cursor.execute("SELECT name FROM Threat WHERE threat_id = ?", (tid,))
                name = cursor.fetchone()[0]
                tk.Label(main_container, text=f"• {name}", font=('Segoe UI', 12), bg=c["bg"], fg=c["error"]).pack(anchor="center")
        else:
            ttk.Label(main_container, text="Идеально! Вы принимали исключительно безопасные решения.", style="Success.TLabel").pack(pady=20)

        cursor = self.conn.cursor()
        cursor.execute("SELECT COUNT(*) FROM UserProgress WHERE module_name LIKE 'Сценарии%'")
        attempt_num = cursor.fetchone()[0] + 1
        cursor.execute("INSERT INTO UserProgress (module_name, score) VALUES (?, ?)", (f"Сценарии {attempt_num}", score))
        self.conn.commit()

    def show_testing_module(self):
        self.current_page = self.show_testing_module
        self.clear_main_frame()
        c = self.colors["dark" if self.is_dark_mode else "light"]

        main_container = tk.Frame(self.main_frame, bg=c["bg"], padx=30, pady=30)
        main_container.pack(fill=tk.BOTH, expand=True)

        ttk.Label(main_container, text="Тестирование знаний", style="Header.TLabel").pack(pady=(0, 10), anchor="w")

        self.progress = ttk.Progressbar(main_container, orient="horizontal", length=500, mode="determinate")
        self.progress.pack(pady=10, anchor="w")

        cursor = self.conn.cursor()
        cursor.execute("SELECT threat_id, question_text, opt1, opt2, opt3, correct_opt, explanation FROM TestQuestion")
        self.questions = cursor.fetchall()
        random.shuffle(self.questions)
        
        self.current_q = 0
        self.correct_answers_count = 0
        self.missed_threats = set()

        self.test_card = tk.Frame(main_container, bg=c["card"], padx=20, pady=20, bd=0)
        self.test_card.pack(fill=tk.X, pady=10)

        self.q_lbl = tk.Label(self.test_card, text="", font=('Segoe UI', 14, 'bold'), bg=c["card"], fg=c["text"], wraplength=600)
        self.q_lbl.pack(pady=10)

        self.var_answer = tk.StringVar(value="")
        self.rb_a = tk.Radiobutton(self.test_card, text="", variable=self.var_answer, value="A", bg=c["card"], fg=c["text"], selectcolor=c["bg"], font=('Segoe UI', 11))
        self.rb_b = tk.Radiobutton(self.test_card, text="", variable=self.var_answer, value="B", bg=c["card"], fg=c["text"], selectcolor=c["bg"], font=('Segoe UI', 11))
        self.rb_c = tk.Radiobutton(self.test_card, text="", variable=self.var_answer, value="C", bg=c["card"], fg=c["text"], selectcolor=c["bg"], font=('Segoe UI', 11))
        for rb in (self.rb_a, self.rb_b, self.rb_c): rb.pack(anchor="w", padx=30, pady=5)

        self.test_feedback = ttk.Label(self.test_card, text="", style="Info.TLabel", wraplength=600)
        self.test_feedback.pack(pady=15)

        self.btn_submit = ttk.Button(self.test_card, text="Ответить", command=self.check_test_answer)
        self.btn_submit.pack(pady=10)
        self.btn_next = ttk.Button(self.test_card, text="Следующий вопрос", command=self.load_next_question)

        self.load_next_question()

    def load_next_question(self):
        self.test_feedback.config(text="")
        self.btn_next.pack_forget()
        self.btn_submit.pack(pady=10)
        self.var_answer.set("")
        for rb in (self.rb_a, self.rb_b, self.rb_c): rb.config(state=tk.NORMAL)

        if self.current_q < len(self.questions):
            self.progress['value'] = (self.current_q / len(self.questions)) * 100
            tid, q_text, opt1, opt2, opt3, self.correct_q_answer, self.curr_q_expl = self.questions[self.current_q]
            self.curr_threat_id = tid
            self.q_lbl.config(text=f"Вопрос {self.current_q + 1} из {len(self.questions)}:\n{q_text}")
            self.rb_a.config(text=opt1); self.rb_b.config(text=opt2); self.rb_c.config(text=opt3)
        else:
            self.progress['value'] = 100
            self.finish_test()

    def check_test_answer(self):
        if not self.var_answer.get(): 
            messagebox.showwarning("Внимание", "Пожалуйста, выберите вариант ответа.")
            return
        
        self.btn_submit.pack_forget()
        for rb in (self.rb_a, self.rb_b, self.rb_c): rb.config(state=tk.DISABLED)

        if self.var_answer.get() == self.correct_q_answer:
            self.correct_answers_count += 1
            self.test_feedback.config(text="Верный ответ!", style="Success.TLabel")
        else:
            self.missed_threats.add(self.curr_threat_id)
            self.test_feedback.config(text=f"Неверно. {self.curr_q_expl}", style="Error.TLabel")
        self.current_q += 1
        self.btn_next.pack(pady=10)

    def finish_test(self):
        self.clear_main_frame()
        c = self.colors["dark" if self.is_dark_mode else "light"]
        main_container = tk.Frame(self.main_frame, bg=c["bg"], padx=30, pady=30)
        main_container.pack(fill=tk.BOTH, expand=True)

        score = int((self.correct_answers_count / len(self.questions)) * 100)
        ttk.Label(main_container, text="Результаты тестирования", style="Header.TLabel").pack(pady=20)
        
        ttk.Label(main_container, text=f"{score}%", font=('Segoe UI', 40, 'bold')).pack(pady=10)
        ttk.Label(main_container, text=f"Правильных ответов: {self.correct_answers_count} из {len(self.questions)}", style="Info.TLabel").pack(pady=5)

        if self.missed_threats:
            ttk.Label(main_container, text="Для улучшения результата повторите разделы:", style="SubHeader.TLabel").pack(pady=(20, 10))
            cursor = self.conn.cursor()
            for tid in self.missed_threats:
                cursor.execute("SELECT name FROM Threat WHERE threat_id = ?", (tid,))
                name = cursor.fetchone()[0]
                tk.Label(main_container, text=f"• {name}", font=('Segoe UI', 12), bg=c["bg"], fg=c["error"]).pack(anchor="center")
        else:
            ttk.Label(main_container, text="Идеально! Вы отлично усвоили материал.", style="Success.TLabel").pack(pady=20)

        cursor = self.conn.cursor()
        cursor.execute("SELECT COUNT(*) FROM UserProgress WHERE module_name LIKE 'Тестирование%'")
        attempt_num = cursor.fetchone()[0] + 1
        cursor.execute("INSERT INTO UserProgress (module_name, score) VALUES (?, ?)", (f"Тестирование {attempt_num}", score))
        self.conn.commit()

    def show_statistics(self):
        self.current_page = self.show_statistics
        self.clear_main_frame()
        c = self.colors["dark" if self.is_dark_mode else "light"]

        main_container = tk.Frame(self.main_frame, bg=c["bg"], padx=30, pady=30)
        main_container.pack(fill=tk.BOTH, expand=True)

        ttk.Label(main_container, text="Журнал успеваемости", style="Header.TLabel").pack(pady=(0, 20), anchor="w")
        
        cursor = self.conn.cursor()
        cursor.execute("SELECT module_name, score FROM UserProgress")
        records = cursor.fetchall()

        if not records:
            ttk.Label(main_container, text="Вы пока не прошли ни одного тестирования или сценария.", style="Info.TLabel").pack(pady=20)
            return

        tree_frame = tk.Frame(main_container, bg=c["bg"])
        tree_frame.pack(fill=tk.BOTH, expand=True)

        tree = ttk.Treeview(tree_frame, columns=("Module", "Score"), show="headings", height=15)
        tree.heading("Module", text="Попытка прохождения")
        tree.heading("Score", text="Результат (Баллы %)")
        tree.column("Module", width=400)
        tree.column("Score", width=200, anchor="center")
        tree.pack(side="left", fill="y", pady=10)
        
        scrollbar = ttk.Scrollbar(tree_frame, orient="vertical", command=tree.yview)
        tree.configure(yscrollcommand=scrollbar.set)
        scrollbar.pack(side="right", fill="y", pady=10)

        for rec in records: 
            tree.insert("", tk.END, values=(rec[0], rec[1]))