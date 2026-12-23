import math
import os
import random
import struct
import tempfile
import tkinter as tk
import wave

try:
    import winsound

    CONST_HAS_WINSOUND = True
except ImportError:
    CONST_HAS_WINSOUND = False


class TorresHanoiPastel3D:
    def __init__(self, dato_root):
        self.root = dato_root
        self.root.title("Torres de Hanoi 3D - Antartida, Pinguino Bonis y Nueva Musica")
        self.root.geometry("1200x740")
        self.root.minsize(1020, 650)
        self.root.configure(bg="#F2FAFF")

        # Paleta pastel antartica (hielo, rosa polar, lila aurora, menta glacial)
        self.bg_main = "#F2FAFF"
        self.bg_panel = "#DCEEFB"
        self.bg_canvas = "#F7FCFF"
        self.bg_side = "#EEF7FE"
        self.accent_rose = "#F06292"
        self.accent_lilac = "#9575CD"
        self.accent_mint = "#26A69A"
        self.accent_peach = "#FF9E80"
        self.accent_sky = "#5C9CE6"
        self.text_ink = "#243B53"
        self.rod_pastel = "#7EC8E3"
        self.base_pastel = "#B8E1FF"

        # Paleta de discos cilindricos 3D: (cuerpo cilindrico, sombra 3D, tapa superior iluminada)
        self.disk_3d_palette = [
            ("#FF9EBB", "#CC5E80", "#FFE0EA"),
            ("#B3E5FC", "#6BA8C7", "#E6F7FF"),
            ("#FFD180", "#C98D34", "#FFF0CC"),
            ("#A5F3E3", "#58A899", "#E0FCF6"),
            ("#E1BEE7", "#9C6EA6", "#F8ECFA"),
            ("#C5CAE9", "#7E85B5", "#EAEDFF"),
            ("#FFCCBC", "#C48774", "#FFE9E0"),
            ("#F48FB1", "#B35275", "#FFD6E5"),
            ("#80DEEA", "#4397A3", "#D4F8FC"),
            ("#Dcedc8", "#8EA872", "#F3FAEB"),
        ]

        self.confetti_colors = [
            "#FF80AB",
            "#80DEEA",
            "#CE93D8",
            "#FFD180",
            "#A5F3E3",
            "#90CAF9",
            "#F48FB1",
        ]

        self.num_disks = 3
        self.towers = {"A": [], "B": [], "C": []}
        self.disk_items = {}
        self.disk_to_tower = {}
        self.moves_queue = []
        self.trace_steps = []
        self.manual_history = []
        self.trace_cards = []
        self.active_trace_idx = 0
        self.move_count = 0
        self.is_animating = False
        self.auto_mode = False
        self.victory_shown = False
        self.sound_enabled = True
        self.music_enabled = True
        self.music_wav_path = None
        self.job_id = None
        self.ambient_id = None

        self.char_x = 180.0
        self.char_y = 480.0
        self.hop_phase = 0.0
        self.current_hop = 0.0
        self.tail_phase = 0.0
        self.aurora_phase = 0.0
        self.blink_timer = 0
        self.is_blinking = False
        self.celebrate_hop = 0.0
        self.carrying_disk = None
        self.carrying_from = None
        self.dragging_with_mouse = False
        self.lifted_height = 0.0
        self.hover_tower = None
        self.confetti_particles = []

        self.clouds = [
            {"x": 120.0, "y": 48.0, "speed": 0.42, "scale": 1.0},
            {"x": 420.0, "y": 38.0, "speed": 0.30, "scale": 0.85},
            {"x": 690.0, "y": 56.0, "speed": 0.48, "scale": 1.1},
        ]
        self.snowflakes = [
            {
                "x": random.uniform(20.0, 760.0),
                "y": random.uniform(10.0, 420.0),
                "r": random.uniform(2.0, 4.3),
                "vy": random.uniform(0.9, 2.2),
                "sway": random.uniform(0.0, math.pi * 2.0),
                "speed_sway": random.uniform(0.04, 0.09),
            }
            for _ in range(36)
        ]

        self._build_ui()
        self._bind_mouse_events()
        self._init_background_music()
        self.root.protocol("WM_DELETE_WINDOW", self._on_close)
        self.root.after(50, self.prepare_session)
        self._start_ambient_loop()

    def _build_new_music_wav(self, dato_filepath):
        """Genera una nueva melodia cristalina antartica en bucle."""
        dato_sample_rate = 22050
        dato_note_dur = 0.21
        dato_samples_per_note = int(dato_sample_rate * dato_note_dur)

        # Nueva melodia alegre estilo carillon polar (Do mayor / La menor / Fa mayor / Sol mayor)
        dato_melody = [
            523.25, 659.25, 783.99, 1046.50, 880.00, 783.99,
            659.25, 880.00, 783.99, 659.25, 587.33, 659.25,
            698.46, 880.00, 1046.50, 987.77, 880.00, 698.46,
            783.99, 987.77, 1174.66, 1046.50, 783.99, 659.25,
        ]

        dato_frames = bytearray()
        for dato_freq in dato_melody:
            for dato_i in range(dato_samples_per_note):
                dato_t = dato_i / dato_sample_rate
                dato_env = math.sin(math.pi * (dato_i / dato_samples_per_note)) ** 0.85
                dato_val = (
                    0.55 * math.sin(2.0 * math.pi * dato_freq * dato_t)
                    + 0.30 * math.sin(2.0 * math.pi * (dato_freq * 2.0) * dato_t)
                    + 0.15 * math.sin(2.0 * math.pi * (dato_freq * 0.5) * dato_t)
                )
                dato_sample = int(max(-1.0, min(1.0, dato_val * dato_env * 0.12)) * 32767)
                dato_frames.extend(struct.pack("<h", dato_sample))

        with wave.open(dato_filepath, "wb") as dato_wf:
            dato_wf.setnchannels(1)
            dato_wf.setsampwidth(2)
            dato_wf.setframerate(dato_sample_rate)
            dato_wf.writeframes(bytes(dato_frames))

    def _init_background_music(self):
        if not CONST_HAS_WINSOUND:
            return
        try:
            dato_fd, dato_path = tempfile.mkstemp(suffix=".wav", prefix="hanoi_antartida_music_")
            os.close(dato_fd)
            self._build_new_music_wav(dato_path)
            self.music_wav_path = dato_path
            if self.music_enabled:
                self._play_background_music()
        except OSError:
            self.music_wav_path = None

    def _play_background_music(self):
        if not CONST_HAS_WINSOUND or not self.music_wav_path or not os.path.exists(self.music_wav_path):
            return
        try:
            winsound.PlaySound(
                self.music_wav_path,
                winsound.SND_FILENAME | winsound.SND_LOOP | winsound.SND_ASYNC,
            )
        except RuntimeError:
            pass

    def _stop_background_music(self):
        if not CONST_HAS_WINSOUND:
            return
        try:
            winsound.PlaySound(None, winsound.SND_PURGE)
        except RuntimeError:
            pass

    def toggle_music(self):
        self.music_enabled = not self.music_enabled
        if self.music_enabled:
            self.music_btn.config(text="Musica: ON", bg="#7E57C2")
            self._play_background_music()
        else:
            self.music_btn.config(text="Musica: OFF", bg="#90A4AE")
            self._stop_background_music()

    def _on_close(self):
        self._stop_background_music()
        if self.music_wav_path and os.path.exists(self.music_wav_path):
            try:
                os.remove(self.music_wav_path)
            except OSError:
                pass
        self.root.destroy()

    def _play_tone(self, dato_freq, dato_duration_ms):
        if not self.sound_enabled or not CONST_HAS_WINSOUND:
            return
        if self.auto_mode and self.num_disks >= 8:
            return
        try:
            winsound.Beep(int(dato_freq), int(dato_duration_ms))
        except RuntimeError:
            pass

    def _play_victory_fanfare(self):
        if not self.sound_enabled or not CONST_HAS_WINSOUND:
            return
        dato_notes = [(523, 105), (659, 105), (784, 105), (1046, 210)]
        for dato_idx, (dato_freq, dato_dur) in enumerate(dato_notes):
            self.root.after(dato_idx * 120, lambda dato_f=dato_freq, dato_d=dato_dur: self._play_tone(dato_f, dato_d))

    def toggle_sound(self):
        self.sound_enabled = not self.sound_enabled
        if self.sound_enabled:
            self.sound_btn.config(text="Sonido: ON", bg="#26A69A")
            self._play_tone(660, 80)
        else:
            self.sound_btn.config(text="Sonido: OFF", bg="#90A4AE")

    def _build_ui(self):
        dato_header = tk.Frame(self.root, bg=self.bg_panel, pady=10, padx=20)
        dato_header.pack(fill="x")

        tk.Label(
            dato_header,
            text="Torres de Hanoi 3D - Antartida & Pinguino (1 a 20 Discos)",
            font=("TkDefaultFont", 14, "bold"),
            bg=self.bg_panel,
            fg="#1B4965",
        ).pack(side="left")

        dato_right_hdr = tk.Frame(dato_header, bg=self.bg_panel)
        dato_right_hdr.pack(side="right")

        self.counter_lbl = tk.Label(
            dato_right_hdr,
            text="Paso: 0 / 7",
            font=("TkDefaultFont", 11, "bold"),
            bg=self.bg_panel,
            fg="#5E35B1",
        )
        self.counter_lbl.pack(side="left", padx=(0, 10))

        self.music_btn = tk.Button(
            dato_right_hdr,
            text="Musica: ON",
            font=("TkDefaultFont", 9, "bold"),
            bg="#7E57C2",
            fg="white",
            activebackground="#5E35B1",
            activeforeground="white",
            relief="flat",
            padx=9,
            pady=4,
            command=self.toggle_music,
        )
        self.music_btn.pack(side="left", padx=(0, 6))

        self.sound_btn = tk.Button(
            dato_right_hdr,
            text="Sonido: ON",
            font=("TkDefaultFont", 9, "bold"),
            bg="#26A69A",
            fg="white",
            activebackground="#00897B",
            activeforeground="white",
            relief="flat",
            padx=9,
            pady=4,
            command=self.toggle_sound,
        )
        self.sound_btn.pack(side="left", padx=(0, 6))

        tk.Button(
            dato_right_hdr,
            text="Manual de Usuario",
            font=("TkDefaultFont", 9, "bold"),
            bg=self.accent_sky,
            fg="white",
            activebackground="#4285D4",
            activeforeground="white",
            relief="flat",
            padx=10,
            pady=4,
            command=self.open_user_manual,
        ).pack(side="left")

        dato_controls = tk.Frame(self.root, bg=self.bg_main, pady=8, padx=20)
        dato_controls.pack(fill="x")

        tk.Label(
            dato_controls,
            text="Discos (1-20):",
            font=("TkDefaultFont", 10, "bold"),
            bg=self.bg_main,
            fg=self.text_ink,
        ).pack(side="left", padx=(0, 5))

        self.disk_var = tk.IntVar(value=3)
        self.disk_spin = tk.Spinbox(
            dato_controls,
            from_=1,
            to=20,
            width=4,
            textvariable=self.disk_var,
            font=("TkDefaultFont", 10),
            bg="#FFFFFF",
            fg=self.text_ink,
            command=self.on_disk_change,
        )
        self.disk_spin.pack(side="left", padx=(0, 12))

        tk.Label(
            dato_controls,
            text="Velocidad:",
            font=("TkDefaultFont", 10, "bold"),
            bg=self.bg_main,
            fg=self.text_ink,
        ).pack(side="left", padx=(0, 5))

        self.speed_var = tk.IntVar(value=450)
        self.speed_scale = tk.Scale(
            dato_controls,
            from_=50,
            to=1100,
            resolution=50,
            orient="horizontal",
            variable=self.speed_var,
            bg=self.bg_main,
            fg=self.text_ink,
            highlightthickness=0,
            troughcolor="#B8E1FF",
            length=115,
        )
        self.speed_scale.pack(side="left", padx=(0, 12))

        self.auto_btn = tk.Button(
            dato_controls,
            text="Auto",
            font=("TkDefaultFont", 10, "bold"),
            bg=self.accent_rose,
            fg="white",
            activebackground=self.accent_lilac,
            activeforeground="white",
            relief="flat",
            padx=12,
            pady=5,
            command=self.toggle_auto,
        )
        self.auto_btn.pack(side="left", padx=3)

        self.step_btn = tk.Button(
            dato_controls,
            text="Siguiente Paso",
            font=("TkDefaultFont", 10, "bold"),
            bg=self.accent_mint,
            fg="white",
            activebackground="#00897B",
            activeforeground="white",
            relief="flat",
            padx=12,
            pady=5,
            command=self.run_single_step,
        )
        self.step_btn.pack(side="left", padx=3)

        self.reset_btn = tk.Button(
            dato_controls,
            text="Reiniciar",
            font=("TkDefaultFont", 10, "bold"),
            bg=self.accent_lilac,
            fg="white",
            activebackground=self.accent_rose,
            activeforeground="white",
            relief="flat",
            padx=12,
            pady=5,
            command=self.prepare_session,
        )
        self.reset_btn.pack(side="left", padx=3)

        dato_main_body = tk.Frame(self.root, bg=self.bg_main, padx=20)
        dato_main_body.pack(fill="both", expand=True, pady=(0, 8))

        dato_left_pane = tk.Frame(dato_main_body, bg=self.bg_main)
        dato_left_pane.pack(side="left", fill="both", expand=True, padx=(0, 12))

        self.canvas = tk.Canvas(
            dato_left_pane,
            bg=self.bg_canvas,
            highlightbackground="#90CAF9",
            highlightthickness=2,
            cursor="hand2",
        )
        self.canvas.pack(fill="both", expand=True)

        dato_move_bar = tk.Frame(
            dato_left_pane,
            bg=self.bg_side,
            pady=6,
            padx=10,
            highlightbackground="#90CAF9",
            highlightthickness=1,
        )
        dato_move_bar.pack(fill="x", pady=(6, 0))

        tk.Label(
            dato_move_bar,
            text="Desplazar Pinguino:",
            font=("TkDefaultFont", 9, "bold"),
            bg=self.bg_side,
            fg=self.text_ink,
        ).pack(side="left", padx=(0, 6))

        dato_btn_style = {
            "font": ("TkDefaultFont", 9, "bold"),
            "fg": "white",
            "relief": "flat",
            "padx": 8,
            "pady": 3,
        }

        tk.Button(
            dato_move_bar, text="Izquierda", bg=self.accent_lilac,
            command=lambda: self.nudge_character(-28), **dato_btn_style
        ).pack(side="left", padx=2)

        tk.Button(
            dato_move_bar, text="Derecha", bg=self.accent_lilac,
            command=lambda: self.nudge_character(28), **dato_btn_style
        ).pack(side="left", padx=2)

        tk.Button(
            dato_move_bar, text="Subir", bg=self.accent_peach,
            command=lambda: self.adjust_lift(16), **dato_btn_style
        ).pack(side="left", padx=2)

        tk.Button(
            dato_move_bar, text="Bajar", bg=self.accent_peach,
            command=lambda: self.adjust_lift(-16), **dato_btn_style
        ).pack(side="left", padx=(2, 10))

        tk.Button(
            dato_move_bar, text="Ir Torre A", bg=self.accent_rose,
            command=lambda: self.select_and_go_tower("A"), **dato_btn_style
        ).pack(side="left", padx=2)

        tk.Button(
            dato_move_bar, text="Ir Torre B", bg=self.accent_rose,
            command=lambda: self.select_and_go_tower("B"), **dato_btn_style
        ).pack(side="left", padx=2)

        tk.Button(
            dato_move_bar, text="Ir Torre C", bg=self.accent_rose,
            command=lambda: self.select_and_go_tower("C"), **dato_btn_style
        ).pack(side="left", padx=2)

        dato_manual_bar = tk.Frame(
            dato_left_pane,
            bg="#E3F2FD",
            pady=6,
            padx=10,
            highlightbackground="#80DEEA",
            highlightthickness=1,
        )
        dato_manual_bar.pack(fill="x", pady=(4, 0))

        tk.Label(
            dato_manual_bar,
            text="Modo Manual:",
            font=("TkDefaultFont", 9, "bold"),
            bg="#E3F2FD",
            fg="#1565C0",
        ).pack(side="left", padx=(0, 6))

        self.tower_var = tk.StringVar(value="A")
        for dato_t_name in ("A", "B", "C"):
            tk.Radiobutton(
                dato_manual_bar,
                text=f"Torre {dato_t_name}",
                variable=self.tower_var,
                value=dato_t_name,
                font=("TkDefaultFont", 9, "bold"),
                bg="#E3F2FD",
                fg=self.text_ink,
                selectcolor="#B3E5FC",
                command=lambda dato_name=dato_t_name: self.select_and_go_tower(dato_name),
            ).pack(side="left", padx=3)

        self.pick_btn = tk.Button(
            dato_manual_bar,
            text="Tomar Disco",
            bg="#7E57C2",
            command=self.manual_pick_disk,
            **dato_btn_style,
        )
        self.pick_btn.pack(side="left", padx=(8, 3))

        self.drop_btn = tk.Button(
            dato_manual_bar,
            text="Soltar en Torre",
            bg="#26A69A",
            command=self.manual_drop_disk,
            **dato_btn_style,
        )
        self.drop_btn.pack(side="left", padx=3)

        dato_side_pane = tk.Frame(
            dato_main_body,
            width=360,
            bg=self.bg_side,
            highlightbackground="#90CAF9",
            highlightthickness=2,
        )
        dato_side_pane.pack(side="right", fill="y")
        dato_side_pane.pack_propagate(False)

        tk.Label(
            dato_side_pane,
            text="Prueba de Escritorio (Traza)",
            font=("TkDefaultFont", 11, "bold"),
            bg=self.bg_panel,
            fg="#1B4965",
            pady=8,
        ).pack(fill="x")

        self.trace_canvas = tk.Canvas(
            dato_side_pane,
            bg="#FFFFFF",
            highlightthickness=0,
        )
        self.trace_scrollbar = tk.Scrollbar(
            dato_side_pane,
            orient="vertical",
            command=self.trace_canvas.yview,
        )
        self.trace_inner = tk.Frame(self.trace_canvas, bg="#FFFFFF", padx=8, pady=8)

        self.trace_inner.bind(
            "<Configure>",
            lambda dato_e: self.trace_canvas.configure(scrollregion=self.trace_canvas.bbox("all")),
        )
        self.trace_canvas.create_window((0, 0), window=self.trace_inner, anchor="nw")
        self.trace_canvas.configure(yscrollcommand=self.trace_scrollbar.set)

        self.trace_scrollbar.pack(side="right", fill="y")
        self.trace_canvas.pack(side="left", fill="both", expand=True)

        dato_footer = tk.Frame(self.root, bg=self.bg_panel, pady=8, padx=20)
        dato_footer.pack(fill="x")

        self.status_lbl = tk.Label(
            dato_footer,
            text="Listo en la Antartida. Arrastra un disco 3D superior o guia al pinguino 3D.",
            font=("TkDefaultFont", 10, "bold"),
            bg=self.bg_panel,
            fg=self.text_ink,
        )
        self.status_lbl.pack(anchor="w")

    def _spawn_confetti(self):
        dato_w_can = max(self.canvas.winfo_width(), 760)
        self.confetti_particles = []
        for _ in range(105):
            self.confetti_particles.append(
                {
                    "x": random.uniform(20.0, dato_w_can - 20.0),
                    "y": random.uniform(-220.0, 20.0),
                    "vx": random.uniform(-1.8, 1.8),
                    "vy": random.uniform(2.4, 5.5),
                    "size": random.uniform(6.0, 11.5),
                    "angle": random.uniform(0.0, math.pi * 2.0),
                    "v_angle": random.uniform(-0.24, 0.24),
                    "color": random.choice(self.confetti_colors),
                }
            )

    def _update_confetti(self):
        if not self.confetti_particles:
            return
        dato_w_can = max(self.canvas.winfo_width(), 760)
        dato_h_can = max(self.canvas.winfo_height(), 450)
        for dato_p in self.confetti_particles:
            dato_p["x"] += dato_p["vx"] + math.sin(dato_p["angle"]) * 0.8
            dato_p["y"] += dato_p["vy"]
            dato_p["angle"] += dato_p["v_angle"]
            if dato_p["y"] > dato_h_can + 20:
                dato_p["x"] = random.uniform(20.0, dato_w_can - 20.0)
                dato_p["y"] = random.uniform(-50.0, -10.0)

    def _draw_confetti(self):
        self.canvas.delete("confetti")
        for dato_p in self.confetti_particles:
            dato_cx, dato_cy = dato_p["x"], dato_p["y"]
            dato_r = dato_p["size"] * 0.5
            dato_w_factor = max(0.25, abs(math.cos(dato_p["angle"])))
            dato_rx = dato_r * dato_w_factor
            dato_ry = dato_r * 0.65
            self.canvas.create_rectangle(
                dato_cx - dato_rx, dato_cy - dato_ry, dato_cx + dato_rx, dato_cy + dato_ry,
                fill=dato_p["color"], outline="", tags="confetti"
            )

    def _draw_victory_banner(self):
        self.canvas.delete("victory_banner")
        if not self.victory_shown:
            return

        dato_w_can = max(self.canvas.winfo_width(), 760)
        dato_h_can = max(self.canvas.winfo_height(), 450)
        dato_box_w = min(450.0, dato_w_can * 0.62)
        dato_box_h = 152.0
        dato_x1 = (dato_w_can - dato_box_w) / 2.0
        dato_y1 = max(26.0, dato_h_can * 0.16)
        dato_x2 = dato_x1 + dato_box_w
        dato_y2 = dato_y1 + dato_box_h

        self.canvas.create_rectangle(
            dato_x1 + 5, dato_y1 + 5, dato_x2 + 5, dato_y2 + 5,
            fill="#B3E5FC", outline="", tags="victory_banner"
        )
        self.canvas.create_rectangle(
            dato_x1, dato_y1, dato_x2, dato_y2,
            fill="#F7FCFF", outline="#0288D1", width=2.5, tags="victory_banner"
        )
        self.canvas.create_rectangle(
            dato_x1, dato_y1, dato_x2, dato_y1 + 34,
            fill="#E1F5FE", outline="#29B6F6", width=1.5, tags="victory_banner"
        )

        self.canvas.create_text(
            (dato_x1 + dato_x2) / 2.0,
            dato_y1 + 17,
            text="FELICITACIONES - TORRE COMPLETADA",
            font=("TkDefaultFont", 11, "bold"),
            fill="#01579B",
            tags="victory_banner",
        )

        dato_min_moves = (2 ** self.num_disks) - 1
        dato_detail = f"Movimientos realizados: {self.move_count} (Minimo ideal: {dato_min_moves})"
        self.canvas.create_text(
            (dato_x1 + dato_x2) / 2.0,
            dato_y1 + 66,
            text=dato_detail,
            font=("TkDefaultFont", 10, "bold"),
            fill=self.text_ink,
            tags="victory_banner",
        )
        self.canvas.create_text(
            (dato_x1 + dato_x2) / 2.0,
            dato_y1 + 92,
            text="El pinguino celebro en la Antartida: todos los discos estan en C.",
            font=("TkDefaultFont", 9),
            fill="#5E35B1",
            tags="victory_banner",
        )

        dato_btn_x1 = (dato_x1 + dato_x2) / 2.0 - 65
        dato_btn_y1 = dato_y1 + 112
        dato_btn_x2 = (dato_x1 + dato_x2) / 2.0 + 65
        dato_btn_y2 = dato_y1 + 138
        dato_btn_rect = self.canvas.create_rectangle(
            dato_btn_x1, dato_btn_y1, dato_btn_x2, dato_btn_y2,
            fill=self.accent_rose, outline="#AD1457", width=1.5, tags="victory_banner"
        )
        dato_btn_txt = self.canvas.create_text(
            (dato_btn_x1 + dato_btn_x2) / 2.0,
            (dato_btn_y1 + dato_btn_y2) / 2.0,
            text="Jugar de Nuevo",
            font=("TkDefaultFont", 9, "bold"),
            fill="white",
            tags="victory_banner",
        )
        self.canvas.tag_bind(dato_btn_rect, "<Button-1>", lambda dato_e: self.prepare_session())
        self.canvas.tag_bind(dato_btn_txt, "<Button-1>", lambda dato_e: self.prepare_session())

    def _trigger_victory_celebration(self):
        if self.victory_shown:
            return
        self.victory_shown = True
        self.celebrate_hop = 22.0
        self._spawn_confetti()
        self._play_victory_fanfare()
        self._redraw_frame()

    def _start_ambient_loop(self):
        def tick():
            dato_w_can = max(self.canvas.winfo_width(), 760)
            dato_h_can = max(self.canvas.winfo_height(), 450)
            dato_base_y = self._get_base_y()

            self.aurora_phase += 0.06
            for dato_c in self.clouds:
                dato_c["x"] += dato_c["speed"]
                if dato_c["x"] > dato_w_can + 50:
                    dato_c["x"] = -45.0

            for dato_sf in self.snowflakes:
                dato_sf["sway"] += dato_sf["speed_sway"]
                dato_sf["x"] += math.sin(dato_sf["sway"]) * 0.75
                dato_sf["y"] += dato_sf["vy"]
                if dato_sf["x"] < 0:
                    dato_sf["x"] = dato_w_can - 5.0
                elif dato_sf["x"] > dato_w_can:
                    dato_sf["x"] = 5.0
                if dato_sf["y"] > dato_base_y + 12:
                    dato_sf["x"] = random.uniform(15.0, max(120.0, dato_w_can - 15.0))
                    dato_sf["y"] = random.uniform(-25.0, -5.0)

            self._update_confetti()

            self.tail_phase += 0.30
            if self.celebrate_hop > 0:
                self.celebrate_hop = max(0.0, self.celebrate_hop - 2.0)

            self.blink_timer += 1
            if not self.is_blinking and self.blink_timer > 70:
                self.is_blinking = True
                self.blink_timer = 0
            elif self.is_blinking and self.blink_timer > 4:
                self.is_blinking = False
                self.blink_timer = 0

            if not self.is_animating and not self.dragging_with_mouse:
                self._redraw_frame()

            self.ambient_id = self.root.after(42, tick)

        self.ambient_id = self.root.after(42, tick)

    def _redraw_frame(self):
        self.char_y = self._get_base_y() - 5
        self.draw_scenery_and_towers()
        dato_hop_total = max(self.current_hop, self.celebrate_hop)
        self.draw_character(
            self.char_x,
            self.char_y,
            hop_height=dato_hop_total,
            carrying=self.carrying_disk is not None,
        )
        self._draw_confetti()
        self._draw_victory_banner()

    def _bind_mouse_events(self):
        self.canvas.bind("<ButtonPress-1>", self._on_mouse_down)
        self.canvas.bind("<B1-Motion>", self._on_mouse_drag)
        self.canvas.bind("<ButtonRelease-1>", self._on_mouse_up)

    def _nearest_tower_to_x(self, dato_x):
        dato_rod_x = self._get_rod_x()
        return min(dato_rod_x.keys(), key=lambda dato_name: abs(dato_rod_x[dato_name] - dato_x))

    def _on_mouse_down(self, dato_event):
        if self.is_animating or self.auto_mode:
            return

        if self.carrying_disk is not None and not self.dragging_with_mouse:
            dst = self._nearest_tower_to_x(dato_event.x)
            self.tower_var.set(dst)
            self.manual_drop_disk()
            return

        dato_clicked = self.canvas.find_overlapping(dato_event.x - 2, dato_event.y - 2, dato_event.x + 2, dato_event.y + 2)
        dato_target_disk = None
        for dato_item_id in reversed(dato_clicked):
            for dato_disk_size, dato_parts in self.disk_items.items():
                if dato_item_id in dato_parts:
                    dato_src_tower = self.disk_to_tower.get(dato_disk_size)
                    if dato_src_tower and self.towers[dato_src_tower] and self.towers[dato_src_tower][-1] == dato_disk_size:
                        dato_target_disk = dato_disk_size
                        break
            if dato_target_disk is not None:
                break

        if dato_target_disk is None:
            dato_near_tower = self._nearest_tower_to_x(dato_event.x)
            self.select_and_go_tower(dato_near_tower)
            return

        dato_src_tower = self.disk_to_tower[dato_target_disk]
        self.tower_var.set(dato_src_tower)
        self.carrying_disk = self.towers[dato_src_tower].pop()
        self.disk_to_tower.pop(self.carrying_disk, None)
        self.carrying_from = dato_src_tower
        self.dragging_with_mouse = True
        self.celebrate_hop = 11.0
        self._play_tone(580, 55)

        self._update_mouse_drag_visuals(dato_event.x, dato_event.y)
        self.status_lbl.config(
            text=f"Arrastrando disco 3D {self.carrying_disk} desde Torre {dato_src_tower}... Suelta sobre otra torre."
        )

    def _on_mouse_drag(self, dato_event):
        if not self.dragging_with_mouse or self.carrying_disk is None:
            return
        self._update_mouse_drag_visuals(dato_event.x, dato_event.y)

    def _update_mouse_drag_visuals(self, dato_mx, dato_my):
        dato_w_canvas = max(self.canvas.winfo_width(), 760)
        dato_clamped_x = max(45.0, min(dato_w_canvas - 45.0, float(dato_mx)))
        dato_nearest = self._nearest_tower_to_x(dato_clamped_x)
        self.tower_var.set(dato_nearest)
        self.hover_tower = dato_nearest

        dato_dx = (dato_clamped_x - 38.0) - self.char_x
        if abs(dato_dx) > 1.0:
            self.hop_phase += abs(dato_dx) * 0.10
            self.char_x = max(35.0, min(dato_w_canvas - 35.0, dato_clamped_x - 38.0))
        dato_hop = abs(math.sin(self.hop_phase)) * 18.0

        self.draw_scenery_and_towers(floating_x=dato_clamped_x, floating_y=float(dato_my))
        self.draw_character(self.char_x, self.char_y, hop_height=dato_hop, carrying=True)
        self._draw_confetti()
        self._draw_victory_banner()

    def _on_mouse_up(self, dato_event):
        if not self.dragging_with_mouse or self.carrying_disk is None:
            return

        dst = self._nearest_tower_to_x(dato_event.x)
        self.tower_var.set(dst)
        self.hover_tower = None
        disk = self.carrying_disk
        src = self.carrying_from

        self.dragging_with_mouse = False
        self.carrying_disk = None
        self.carrying_from = None
        self.lifted_height = 0.0

        if self.towers[dst] and self.towers[dst][-1] < disk:
            self.towers[src].append(disk)
            self.current_hop = 0.0
            self.celebrate_hop = 6.0
            self._play_tone(240, 120)
            self._redraw_frame()
            self.status_lbl.config(
                text=f"No permitido: el disco {disk} es mas grande que el disco {self.towers[dst][-1]} en Torre {dst}."
            )
            return

        self.towers[dst].append(disk)
        if src != dst:
            self.move_count += 1
            self._play_tone(740, 65)
            self.manual_history.append(
                {
                    "step": self.move_count,
                    "desc": f"Mouse Disco {disk}: {src} -> {dst}",
                    "A": list(self.towers["A"]),
                    "B": list(self.towers["B"]),
                    "C": list(self.towers["C"]),
                }
            )
            self._append_manual_trace_card(self.manual_history[-1])

        dato_total_moves = (2 ** self.num_disks) - 1
        self.counter_lbl.config(text=f"Paso: {self.move_count} / {dato_total_moves}")
        self.current_hop = 0.0
        self.celebrate_hop = 13.0
        self._redraw_frame()

        if len(self.towers["C"]) == self.num_disks:
            self._trigger_victory_celebration()
            self.status_lbl.config(
                text=f"Felicitaciones. Completado con el mouse en {self.move_count} movimientos."
            )
        else:
            self.status_lbl.config(
                text=f"Disco 3D {disk} soltado en Torre {dst} | A={len(self.towers['A'])}d, B={len(self.towers['B'])}d, C={len(self.towers['C'])}d"
            )

    def open_user_manual(self):
        dato_win = tk.Toplevel(self.root)
        dato_win.title("Manual de Usuario - Torres de Hanoi 3D Antartida")
        dato_win.geometry("560x540")
        dato_win.configure(bg="#F2FAFF")

        tk.Label(
            dato_win,
            text="Manual de Usuario - Torres de Hanoi 3D",
            font=("TkDefaultFont", 13, "bold"),
            bg="#DCEEFB",
            fg="#1B4965",
            pady=10,
        ).pack(fill="x")

        dato_txt_frame = tk.Frame(dato_win, bg="#F2FAFF", padx=14, pady=10)
        dato_txt_frame.pack(fill="both", expand=True)

        dato_scroll = tk.Scrollbar(dato_txt_frame, orient="vertical")
        dato_text_box = tk.Text(
            dato_txt_frame,
            wrap="word",
            font=("TkDefaultFont", 9),
            bg="#F7FCFF",
            fg=self.text_ink,
            padx=10,
            pady=10,
            yscrollcommand=dato_scroll.set,
        )
        dato_scroll.config(command=dato_text_box.yview)

        dato_manual_content = (
            "1. OBJETIVO DEL JUEGO\n"
            "Trasladar todos los discos cilindricos 3D (de 1 hasta 20) desde la Torre A hasta la Torre C:\n"
            "- Solo se puede mover un disco a la vez (el disco superior de cada torre).\n"
            "- Nunca se puede colocar un disco grande encima de uno mas pequeno.\n"
            "- El minimo de movimientos es (2^n) - 1.\n\n"
            "2. TEMATICA ANTARTICA Y PINGUINO 3D\n"
            "- Disfruta de aurora boreal, copos de nieve, icebergs 3D, discos cilindricos y un pinguino 3D animado.\n"
            "- Usa Musica: ON/OFF y Sonido: ON/OFF cuando quieras.\n\n"
            "3. MOVER CON EL MOUSE Y CONTROLES\n"
            "- Arrastra el disco superior de una torre con el clic izquierdo y sueltalo en otra torre.\n"
            "- Usa Auto, Siguiente Paso, Reiniciar o los botones de desplazamiento y modo manual.\n\n"
            "4. CELEBRACION FINAL\n"
            "- Al completar la Torre C aparecen el mensaje de felicitacion, confeti y fanfarria."
        )

        dato_text_box.insert("1.0", dato_manual_content)
        dato_text_box.config(state="disabled")

        dato_scroll.pack(side="right", fill="y")
        dato_text_box.pack(side="left", fill="both", expand=True)

        tk.Button(
            dato_win,
            text="Cerrar",
            font=("TkDefaultFont", 9, "bold"),
            bg=self.accent_rose,
            fg="white",
            relief="flat",
            padx=14,
            pady=5,
            command=dato_win.destroy,
        ).pack(pady=(0, 10))

    def _schedule(self, dato_delay_ms, dato_callback):
        if self.job_id is not None:
            try:
                self.root.after_cancel(self.job_id)
            except tk.TclError:
                pass
        self.job_id = self.root.after(max(1, int(dato_delay_ms)), dato_callback)

    def on_disk_change(self):
        if not self.is_animating:
            self.prepare_session()

    def _get_rod_x(self):
        dato_w = self.canvas.winfo_width()
        if dato_w < 200:
            dato_w = 760
        return {"A": dato_w * 0.22, "B": dato_w * 0.50, "C": dato_w * 0.78}

    def _get_base_y(self):
        dato_h = self.canvas.winfo_height()
        if dato_h < 200:
            dato_h = 450
        return dato_h - 78

    def _get_rod_top_y(self):
        return 92

    def _get_disk_metrics(self):
        dato_avail_h = max(140, self._get_base_y() - self._get_rod_top_y() - 18)
        dato_slot_h = dato_avail_h / max(1, self.num_disks)
        dato_disk_h = max(7.0, min(23.0, dato_slot_h * 0.78))
        dato_gap = max(1.0, min(3.0, dato_slot_h * 0.18))
        return dato_disk_h, dato_gap

    def draw_scenery_and_towers(self, floating_x=None, floating_y=None):
        self.canvas.delete("scenery")
        self.canvas.delete("disk")
        self.disk_items.clear()
        self.disk_to_tower.clear()

        dato_w = max(self.canvas.winfo_width(), 760)
        dato_h = max(self.canvas.winfo_height(), 450)
        dato_base_y = self._get_base_y()
        dato_rod_top_y = self._get_rod_top_y()
        dato_rod_x = self._get_rod_x()

        # Cielo polar pastel y aurora boreal animada
        dato_wave1 = math.sin(self.aurora_phase) * 8.0
        dato_wave2 = math.cos(self.aurora_phase * 0.8 + 1.2) * 7.0
        self.canvas.create_polygon(
            0, 18 + dato_wave1,
            dato_w * 0.35, 34 - dato_wave2,
            dato_w * 0.70, 16 + dato_wave1,
            dato_w, 30 - dato_wave2,
            dato_w, 68 - dato_wave1,
            dato_w * 0.65, 52 + dato_wave2,
            dato_w * 0.30, 68 - dato_wave1,
            0, 54 + dato_wave2,
            fill="#D5F5F0", outline="", tags="scenery"
        )
        self.canvas.create_polygon(
            dato_w * 0.12, 26 - dato_wave2,
            dato_w * 0.48, 12 + dato_wave1,
            dato_w * 0.85, 28 - dato_wave2,
            dato_w, 22 + dato_wave1,
            dato_w, 46 - dato_wave2,
            dato_w * 0.78, 52 + dato_wave1,
            dato_w * 0.42, 36 - dato_wave2,
            dato_w * 0.10, 48 + dato_wave1,
            fill="#E8D8FA", outline="", tags="scenery"
        )

        # Icebergs y montanas nevadas 3D al fondo
        dato_horizon_y = dato_base_y - 4
        dato_icebergs = [
            (dato_w * 0.08, dato_horizon_y, 75, 86, "#CBEAF7", "#99D1EB", "#EBF8FF"),
            (dato_w * 0.36, dato_horizon_y, 65, 68, "#D4EFFA", "#A3D7F0", "#F2FBFF"),
            (dato_w * 0.65, dato_horizon_y, 82, 78, "#CBEAF7", "#99D1EB", "#EBF8FF"),
            (dato_w * 0.90, dato_horizon_y, 70, 92, "#C2E4F5", "#8BC7E6", "#EBF8FF"),
        ]
        for dato_ix, dato_iy, dato_iw, dato_ih, dato_front_ice, dato_side_ice, dato_hi_ice in dato_icebergs:
            dato_peak_x = dato_ix + math.sin(self.aurora_phase * 0.5 + dato_ix * 0.01) * 2.5
            dato_peak_y = dato_iy - dato_ih
            # Cara derecha sombreada del iceberg 3D
            self.canvas.create_polygon(
                dato_peak_x, dato_peak_y,
                dato_ix + dato_iw * 0.58, dato_iy,
                dato_ix, dato_iy,
                fill=dato_side_ice, outline="#7FB3D5", width=1.2, tags="scenery"
            )
            # Cara frontal iluminada del iceberg 3D
            self.canvas.create_polygon(
                dato_peak_x, dato_peak_y,
                dato_ix, dato_iy,
                dato_ix - dato_iw * 0.56, dato_iy,
                fill=dato_front_ice, outline="#7FB3D5", width=1.2, tags="scenery"
            )
            # Reflejo nevado en la cumbre
            self.canvas.create_polygon(
                dato_peak_x, dato_peak_y + 4,
                dato_peak_x + dato_iw * 0.12, dato_peak_y + dato_ih * 0.32,
                dato_peak_x - dato_iw * 0.14, dato_peak_y + dato_ih * 0.30,
                fill=dato_hi_ice, outline="", tags="scenery"
            )

        # Nubes polares esponjosas flotantes
        for dato_c in self.clouds:
            dato_cx, dato_cy, dato_sc = dato_c["x"], dato_c["y"], dato_c["scale"]
            self.canvas.create_oval(dato_cx - 26 * dato_sc, dato_cy - 11 * dato_sc, dato_cx + 10 * dato_sc, dato_cy + 13 * dato_sc, fill="#FFFFFF", outline="#D6EAF8", width=1, tags="scenery")
            self.canvas.create_oval(dato_cx - 8 * dato_sc, dato_cy - 18 * dato_sc, dato_cx + 22 * dato_sc, dato_cy + 11 * dato_sc, fill="#FFFFFF", outline="#D6EAF8", width=1, tags="scenery")
            self.canvas.create_oval(dato_cx + 10 * dato_sc, dato_cy - 9 * dato_sc, dato_cx + 35 * dato_sc, dato_cy + 13 * dato_sc, fill="#FFFFFF", outline="#D6EAF8", width=1, tags="scenery")

        # Copos de nieve animados cayendo
        for dato_sf in self.snowflakes:
            dato_sx = (dato_sf["x"] / 760.0) * dato_w if dato_w != 760 else dato_sf["x"]
            dato_sy = dato_sf["y"]
            dato_r = dato_sf["r"]
            self.canvas.create_oval(
                dato_sx - dato_r, dato_sy - dato_r, dato_sx + dato_r, dato_sy + dato_r,
                fill="#FFFFFF", outline="#B3E5FC", width=0.8, tags="scenery"
            )

        # Banquisa / suelo nevado antartico en perspectiva 3D
        self.canvas.create_rectangle(0, dato_base_y + 10, dato_w, dato_h, fill="#E3F4FC", outline="", tags="scenery")
        self.canvas.create_line(0, dato_base_y + 10, dato_w, dato_base_y + 10, fill="#81D4FA", width=2, tags="scenery")

        # Base principal de hielo 3D (bloque frontal + cara superior nevada)
        dato_bx1, dato_bx2 = dato_w * 0.07, dato_w * 0.93
        self.canvas.create_rectangle(
            dato_bx1, dato_base_y + 6, dato_bx2, dato_base_y + 18,
            fill="#89C4E1", outline="#1B4965", width=1, tags="scenery"
        )
        self.canvas.create_polygon(
            dato_bx1 + 10, dato_base_y - 4,
            dato_bx2 - 10, dato_base_y - 4,
            dato_bx2, dato_base_y + 6,
            dato_bx1, dato_base_y + 6,
            fill="#F2FBFF", outline="#4FC3F7", width=1.5, tags="scenery"
        )

        # Varillas cilindricas 3D polares
        for dato_name, dato_x in dato_rod_x.items():
            dato_is_sel = dato_name == self.tower_var.get()
            dato_is_hover = dato_name == self.hover_tower
            dato_main_col = "#9575CD" if dato_is_hover else ("#7E57C2" if dato_is_sel else "#81D4FA")
            dato_shade_col = "#5E35B1" if dato_is_hover else ("#512DA8" if dato_is_sel else "#4FC3F7")
            dato_hi_col = "#EDE7F6" if (dato_is_hover or dato_is_sel) else "#E1F5FE"

            # Sombra eliptica en la base para cada torre
            self.canvas.create_oval(
                dato_x - 28, dato_base_y - 1, dato_x + 28, dato_base_y + 10,
                fill="#A8D5E8", outline="", tags="scenery"
            )
            # Base cilindrica de la varilla
            self.canvas.create_oval(
                dato_x - 6, dato_base_y - 1, dato_x + 6, dato_base_y + 5,
                fill=dato_shade_col, outline="#1B4965", width=1.1, tags="scenery"
            )
            # Cuerpo cilindrico de la varilla
            self.canvas.create_rectangle(
                dato_x - 6, dato_rod_top_y, dato_x + 6, dato_base_y + 2,
                fill=dato_main_col, outline="#1B4965", width=1.2, tags="scenery"
            )
            self.canvas.create_rectangle(
                dato_x + 1, dato_rod_top_y, dato_x + 6, dato_base_y + 2,
                fill=dato_shade_col, outline="", tags="scenery"
            )
            self.canvas.create_line(
                dato_x - 3, dato_rod_top_y + 2, dato_x - 3, dato_base_y,
                fill=dato_hi_col, width=2, tags="scenery"
            )
            # Remate superior esferico 3D (cristalito de hielo/rosa pastel)
            self.canvas.create_oval(
                dato_x - 8, dato_rod_top_y - 9, dato_x + 8, dato_rod_top_y + 6,
                fill="#F48FB1" if not (dato_is_sel or dato_is_hover) else "#FF80AB",
                outline="#1B4965", width=1.2, tags="scenery"
            )
            self.canvas.create_oval(
                dato_x - 5, dato_rod_top_y - 7, dato_x - 1, dato_rod_top_y - 3,
                fill="#FFFFFF", outline="", tags="scenery"
            )
            self.canvas.create_text(
                dato_x,
                dato_base_y + 30,
                text=f"Torre {dato_name}",
                font=("TkDefaultFont", 10, "bold"),
                fill="#5E35B1" if (dato_is_sel or dato_is_hover) else self.text_ink,
                tags="scenery",
            )

        dato_disk_h, dato_gap = self._get_disk_metrics()
        for dato_name, dato_stack in self.towers.items():
            dato_x = dato_rod_x[dato_name]
            for dato_level, dato_disk_size in enumerate(dato_stack):
                self.disk_to_tower[dato_disk_size] = dato_name
                self._create_3d_disk(dato_disk_size, dato_x, dato_base_y, dato_level, dato_disk_h, dato_gap)

        if self.carrying_disk is not None:
            dato_sel_x = dato_rod_x[self.tower_var.get()] if floating_x is None else floating_x
            dato_fy = (
                max(22.0, dato_rod_top_y - 26 - self.lifted_height * 0.4)
                if floating_y is None
                else max(18.0, min(dato_base_y - dato_disk_h - 6, floating_y - dato_disk_h / 2))
            )
            self._create_floating_3d_disk(self.carrying_disk, dato_sel_x, dato_fy, dato_disk_h)

    def _disk_coords(self, dato_disk_size, dato_center_x, dato_base_y, dato_level, dato_disk_h=23.0, dato_gap=3.0):
        dato_max_w = 162
        dato_min_w = 48
        if self.num_disks == 1:
            width = 110
        else:
            dato_ratio = (dato_disk_size - 1) / (self.num_disks - 1)
            width = dato_min_w + dato_ratio * (dato_max_w - dato_min_w)

        dato_y2 = dato_base_y - (dato_level * (dato_disk_h + dato_gap))
        dato_y1 = dato_y2 - dato_disk_h
        dato_x1 = dato_center_x - width / 2
        dato_x2 = dato_center_x + width / 2
        return dato_x1, dato_y1, dato_x2, dato_y2

    def _paint_3d_disk_box(self, dato_x1, dato_y1, dato_x2, dato_y2, dato_disk_size, is_floating=False):
        """Dibuja un disco cilindrico 3D en perspectiva isometrica con tapa superior, cuerpo y sombra."""
        dato_front_col, dato_shade_col, dato_top_col = self.disk_3d_palette[(dato_disk_size - 1) % len(self.disk_3d_palette)]
        dato_h_box = max(5.0, dato_y2 - dato_y1)
        dato_w_box = max(20.0, dato_x2 - dato_x1)
        dato_cx = (dato_x1 + dato_x2) / 2.0

        dato_ry = min(6.5, max(2.2, dato_h_box * 0.30))
        dato_body_top = dato_y1 + dato_ry * 0.45
        dato_body_bot = dato_y2 - dato_ry * 0.45
        if dato_body_bot <= dato_body_top + 1.5:
            dato_body_top = dato_y1 + 1.0
            dato_body_bot = dato_y2 - 1.0

        dato_outline_col = "#5E35B1" if is_floating else "#1B4965"
        dato_outline_w = 1.8 if (is_floating or self.num_disks <= 12) else 1.1

        # 1. Sombra proyectada debajo del cilindro 3D
        dato_shadow_offset = 6.0 if is_floating else 2.5
        dato_shadow_id = self.canvas.create_oval(
            dato_x1 + 3, dato_body_bot + dato_shadow_offset - dato_ry * 0.4,
            dato_x2 + 4, dato_body_bot + dato_shadow_offset + dato_ry * 1.1,
            fill="#B7DDF0", outline="", tags="disk"
        )

        # 2. Base curva inferior del cilindro (elipse)
        dato_bot_oval_id = self.canvas.create_oval(
            dato_x1, dato_body_bot - dato_ry,
            dato_x2, dato_body_bot + dato_ry,
            fill=dato_shade_col, outline=dato_outline_col, width=dato_outline_w, tags="disk"
        )

        # 3. Cuerpo lateral del cilindro 3D
        dato_body_rect_id = self.canvas.create_rectangle(
            dato_x1, dato_body_top,
            dato_x2, dato_body_bot,
            fill=dato_front_col, outline="", tags="disk"
        )
        dato_shade_rect_id = self.canvas.create_rectangle(
            dato_cx + dato_w_box * 0.14, dato_body_top,
            dato_x2, dato_body_bot,
            fill=dato_shade_col, outline="", tags="disk"
        )
        dato_spec_rect_id = self.canvas.create_rectangle(
            dato_x1 + dato_w_box * 0.14, dato_body_top,
            dato_x1 + dato_w_box * 0.25, dato_body_bot,
            fill=dato_top_col, outline="", tags="disk"
        )
        dato_left_edge = self.canvas.create_line(
            dato_x1, dato_body_top, dato_x1, dato_body_bot,
            fill=dato_outline_col, width=dato_outline_w, tags="disk"
        )
        dato_right_edge = self.canvas.create_line(
            dato_x2, dato_body_top, dato_x2, dato_body_bot,
            fill=dato_outline_col, width=dato_outline_w, tags="disk"
        )

        # 4. Cara superior eliptica iluminada (tapa 3D del disco)
        dato_top_oval_id = self.canvas.create_oval(
            dato_x1, dato_body_top - dato_ry,
            dato_x2, dato_body_top + dato_ry,
            fill=dato_top_col, outline=dato_outline_col, width=dato_outline_w, tags="disk"
        )

        # 5. Orificio central 3D por donde pasa la varilla
        dato_hole_rx = min(10.0, dato_w_box * 0.14)
        dato_hole_ry = max(1.2, dato_ry * 0.42)
        dato_hole_id = self.canvas.create_oval(
            dato_cx - dato_hole_rx, dato_body_top - dato_hole_ry,
            dato_cx + dato_hole_rx, dato_body_top + dato_hole_ry,
            fill=dato_shade_col, outline=dato_outline_col, width=1.0, tags="disk"
        )

        dato_txt_id = None
        if dato_h_box >= 11:
            dato_font_sz = 8 if dato_h_box >= 16 else 7
            dato_txt_y = max(dato_body_top + dato_ry * 0.55, (dato_body_top + dato_body_bot) / 2.0 + 1.0)
            dato_txt_id = self.canvas.create_text(
                dato_cx,
                dato_txt_y,
                text=str(dato_disk_size),
                font=("TkDefaultFont", dato_font_sz, "bold"),
                fill="#243B53",
                tags="disk",
            )
        return (
            dato_body_rect_id,
            dato_bot_oval_id,
            dato_shade_rect_id,
            dato_spec_rect_id,
            dato_left_edge,
            dato_right_edge,
            dato_top_oval_id,
            dato_hole_id,
            dato_shadow_id,
            dato_txt_id,
        )

    def _create_3d_disk(self, dato_disk_size, dato_center_x, dato_base_y, dato_level, dato_disk_h, dato_gap):
        dato_x1, dato_y1, dato_x2, dato_y2 = self._disk_coords(dato_disk_size, dato_center_x, dato_base_y, dato_level, dato_disk_h, dato_gap)
        self.disk_items[dato_disk_size] = self._paint_3d_disk_box(dato_x1, dato_y1, dato_x2, dato_y2, dato_disk_size, is_floating=False)

    def _create_floating_3d_disk(self, dato_disk_size, dato_center_x, dato_y1, dato_disk_h):
        dato_max_w = 162
        dato_min_w = 48
        if self.num_disks == 1:
            width = 110
        else:
            dato_ratio = (dato_disk_size - 1) / (self.num_disks - 1)
            width = dato_min_w + dato_ratio * (dato_max_w - dato_min_w)
        dato_x1 = dato_center_x - width / 2
        dato_x2 = dato_center_x + width / 2
        dato_y2 = dato_y1 + dato_disk_h
        self.disk_items[dato_disk_size] = self._paint_3d_disk_box(dato_x1, dato_y1, dato_x2, dato_y2, dato_disk_size, is_floating=True)

    def draw_character(self, dato_x, dato_y, hop_height=0.0, carrying=False):
        """Dibuja un pinguino 3D bien bonis y animado con gorrito pastel, bufanda y aletas."""
        self.canvas.delete("character")
        dato_py = dato_y - hop_height - self.lifted_height
        dato_squash = max(0.0, 1.0 - hop_height / 24.0) * 2.2
        dato_waddle = math.sin(self.hop_phase * 2.2) * 3.5
        dato_flap = math.sin(self.tail_phase * 1.4) * (10.0 if carrying else 5.5)

        # 1. Sombra eliptica en la nieve
        dato_shadow_rx = max(12.0, 21.0 - hop_height * 0.35)
        self.canvas.create_oval(
            dato_x - dato_shadow_rx, dato_y + 14, dato_x + dato_shadow_rx, dato_y + 22,
            fill="#A8D5E8", outline="", tags="character"
        )

        # 2. Patitas anaranjadas 3D animadas
        dato_foot_lift = min(5.0, hop_height * 0.28)
        self.canvas.create_oval(
            dato_x - 14 - dato_waddle, dato_py + 11 - dato_foot_lift,
            dato_x - 2 - dato_waddle, dato_py + 19 - dato_foot_lift,
            fill="#FFA726", outline="#E65100", width=1.3, tags="character"
        )
        self.canvas.create_oval(
            dato_x + 3 + dato_waddle, dato_py + 11 - dato_foot_lift,
            dato_x + 15 + dato_waddle, dato_py + 19 - dato_foot_lift,
            fill="#FFB74D", outline="#E65100", width=1.3, tags="character"
        )

        # 3. Cuerpo 3D redondeado del pinguino (sombra azul noche + cuerpo + barriguita crema/blanca)
        dato_bx1 = dato_x - 16 - dato_squash * 0.4
        dato_by1 = dato_py - 14 + dato_squash * 0.5
        dato_bx2 = dato_x + 16 + dato_squash * 0.4
        dato_by2 = dato_py + 13

        # Profundidad 3D lateral
        self.canvas.create_oval(
            dato_bx1 + 2, dato_by1 + 1, dato_bx2 + 3, dato_by2 + 1,
            fill="#1A2B42", outline="", tags="character"
        )
        self.canvas.create_oval(
            dato_bx1, dato_by1, dato_bx2, dato_by2,
            fill="#2C3E50", outline="#102030", width=1.5, tags="character"
        )
        # Barriguita 3D suave
        self.canvas.create_oval(
            dato_x - 10, dato_py - 8, dato_x + 11, dato_py + 11,
            fill="#F7FCFF", outline="#B0BEC5", width=1.0, tags="character"
        )
        # Brillo lateral en el lomo del pinguino
        self.canvas.create_oval(
            dato_bx1 + 2, dato_by1 + 3, dato_bx1 + 8, dato_by2 - 4,
            fill="#4A6572", outline="", tags="character"
        )

        # 4. Bufanda pastel bonis con colita que ondea
        self.canvas.create_oval(
            dato_x - 14, dato_py - 15, dato_x + 14, dato_py - 8,
            fill="#FF80AB", outline="#AD1457", width=1.3, tags="character"
        )
        self.canvas.create_polygon(
            dato_x - 9, dato_py - 11,
            dato_x - 19, dato_py - 4 + dato_flap * 0.35,
            dato_x - 11, dato_py - 2 + dato_flap * 0.35,
            fill="#FF80AB", outline="#AD1457", width=1.2, tags="character"
        )

        # 5. Cabeza 3D tierna del pinguino
        dato_head_bob = math.sin(self.tail_phase * 0.9) * 1.4
        dato_hx = dato_x + 2
        dato_hy = dato_py - 24 + dato_head_bob

        self.canvas.create_oval(
            dato_hx - 14, dato_hy - 12, dato_hx + 15, dato_hy + 11,
            fill="#2C3E50", outline="#102030", width=1.5, tags="character"
        )
        # Carita clara en forma de corazon/ovalada
        self.canvas.create_oval(
            dato_hx - 9, dato_hy - 7, dato_hx + 12, dato_hy + 9,
            fill="#FFFFFF", outline="", tags="character"
        )

        # Gorrito pastel con pompón
        self.canvas.create_polygon(
            dato_hx - 13, dato_hy - 7,
            dato_hx + 1, dato_hy - 23,
            dato_hx + 13, dato_hy - 7,
            fill="#BA68C8", outline="#6A1B9A", width=1.3, tags="character"
        )
        self.canvas.create_oval(
            dato_hx - 14, dato_hy - 10, dato_hx + 14, dato_hy - 5,
            fill="#F8BBD0", outline="#AD1457", width=1.1, tags="character"
        )
        self.canvas.create_oval(
            dato_hx - 3, dato_hy - 27, dato_hx + 5, dato_hy - 19,
            fill="#FF80AB", outline="#AD1457", width=1.2, tags="character"
        )

        # Mejillas rosadas bien bonis
        self.canvas.create_oval(
            dato_hx - 8, dato_hy + 0, dato_hx - 3, dato_hy + 4,
            fill="#FF80AB", outline="", tags="character"
        )
        self.canvas.create_oval(
            dato_hx + 7, dato_hy + 0, dato_hx + 12, dato_hy + 4,
            fill="#FF80AB", outline="", tags="character"
        )

        # Ojos brillantes con parpadeo
        if self.is_blinking:
            self.canvas.create_line(dato_hx - 6, dato_hy - 2, dato_hx - 1, dato_hy - 2, fill="#102030", width=1.6, tags="character")
            self.canvas.create_line(dato_hx + 4, dato_hy - 2, dato_hx + 9, dato_hy - 2, fill="#102030", width=1.6, tags="character")
        else:
            self.canvas.create_oval(dato_hx - 6, dato_hy - 5, dato_hx - 1, dato_hy + 1, fill="#102030", outline="", tags="character")
            self.canvas.create_oval(dato_hx - 5, dato_hy - 4, dato_hx - 3, dato_hy - 2, fill="#FFFFFF", outline="", tags="character")
            self.canvas.create_oval(dato_hx + 4, dato_hy - 5, dato_hx + 9, dato_hy + 1, fill="#102030", outline="", tags="character")
            self.canvas.create_oval(dato_hx + 5, dato_hy - 4, dato_hx + 7, dato_hy - 2, fill="#FFFFFF", outline="", tags="character")

        # Piquito anaranjado 3D
        self.canvas.create_polygon(
            dato_hx - 2, dato_hy + 1,
            dato_hx + 6, dato_hy + 1,
            dato_hx + 2, dato_hy + 6,
            fill="#FF9800", outline="#E65100", width=1.1, tags="character"
        )

        # 6. Aletas 3D animadas (se levantan mas si lleva un disco o celebra)
        if carrying or self.celebrate_hop > 2.0:
            dato_left_tip_y = dato_py - 22 - dato_flap * 0.4
            dato_right_tip_y = dato_py - 24 + dato_flap * 0.4
        else:
            dato_left_tip_y = dato_py + 5 + dato_flap * 0.6
            dato_right_tip_y = dato_py + 5 - dato_flap * 0.6

        # Aleta izquierda
        self.canvas.create_polygon(
            dato_x - 14, dato_py - 7,
            dato_x - 25, dato_left_tip_y,
            dato_x - 13, dato_py + 4,
            fill="#2C3E50", outline="#102030", width=1.3, tags="character"
        )
        # Aleta derecha
        self.canvas.create_polygon(
            dato_x + 14, dato_py - 7,
            dato_x + 25, dato_right_tip_y,
            dato_x + 13, dato_py + 4,
            fill="#37474F", outline="#102030", width=1.3, tags="character"
        )

    def nudge_character(self, dato_dx):
        if self.is_animating:
            return
        dato_w = max(self.canvas.winfo_width(), 760)
        self.char_x = max(35.0, min(dato_w - 35.0, self.char_x + dato_dx))
        self.current_hop = 12.0
        self.celebrate_hop = 9.0
        self._play_tone(520, 40)
        self._redraw_frame()
        self._schedule(140, lambda: setattr(self, "current_hop", 0.0))

    def adjust_lift(self, dato_dy):
        if self.is_animating:
            return
        self.lifted_height = max(0.0, min(90.0, self.lifted_height + dato_dy))
        self.current_hop = 7.0
        self._play_tone(600, 40)
        self._redraw_frame()
        self._schedule(120, lambda: setattr(self, "current_hop", 0.0))

    def select_and_go_tower(self, dato_tower_name):
        if self.is_animating:
            return
        self.tower_var.set(dato_tower_name)
        dato_rod_x = self._get_rod_x()
        self.char_x = dato_rod_x[dato_tower_name] - 38
        self.current_hop = 15.0
        self.celebrate_hop = 11.0
        self._play_tone(560, 45)
        self._redraw_frame()
        self._schedule(160, lambda: setattr(self, "current_hop", 0.0))

    def manual_pick_disk(self):
        if self.is_animating or self.auto_mode:
            return
        if self.carrying_disk is not None:
            self.status_lbl.config(text="Ya tienes un disco levantado. Usa 'Soltar en Torre' o suelta el mouse.")
            return
        dato_t_name = self.tower_var.get()
        if not self.towers[dato_t_name]:
            self.status_lbl.config(text=f"La Torre {dato_t_name} no tiene discos para tomar.")
            self._play_tone(260, 90)
            return

        self.carrying_disk = self.towers[dato_t_name].pop()
        self.carrying_from = dato_t_name
        self.celebrate_hop = 11.0
        self._play_tone(620, 60)
        self._redraw_frame()
        self.status_lbl.config(
            text=f"Disco {self.carrying_disk} tomado de Torre {dato_t_name}. Elige torre destino y pulsa 'Soltar en Torre'."
        )

    def manual_drop_disk(self):
        if self.is_animating or self.auto_mode or self.carrying_disk is None:
            return
        dst = self.tower_var.get()
        disk = self.carrying_disk
        src = self.carrying_from

        if self.towers[dst] and self.towers[dst][-1] < disk:
            self._play_tone(240, 120)
            self.status_lbl.config(
                text=f"Movimiento no valido: no puedes poner el disco {disk} sobre el disco {self.towers[dst][-1]}."
            )
            return

        self.towers[dst].append(disk)
        self.carrying_disk = None
        self.carrying_from = None
        self.dragging_with_mouse = False
        self.lifted_height = 0.0

        if src != dst:
            self.move_count += 1
            self._play_tone(760, 65)
            self.manual_history.append(
                {
                    "step": self.move_count,
                    "desc": f"Manual Disco {disk}: {src} -> {dst}",
                    "A": list(self.towers["A"]),
                    "B": list(self.towers["B"]),
                    "C": list(self.towers["C"]),
                }
            )
            self._append_manual_trace_card(self.manual_history[-1])

        dato_total_moves = (2 ** self.num_disks) - 1
        self.counter_lbl.config(text=f"Paso: {self.move_count} / {dato_total_moves}")
        self.current_hop = 0.0
        self.celebrate_hop = 13.0
        self._redraw_frame()

        if len(self.towers["C"]) == self.num_disks:
            self._trigger_victory_celebration()
            self.status_lbl.config(
                text=f"Felicitaciones. Completado manualmente en {self.move_count} movimientos."
            )
        else:
            self.status_lbl.config(
                text=f"Disco 3D {disk} colocado en Torre {dst} | A={len(self.towers['A'])}d, B={len(self.towers['B'])}d, C={len(self.towers['C'])}d"
            )

    def hanoi_recursivo(self, dato_n, dato_origen, dato_auxiliar, dato_destino):
        if dato_n == 1:
            self.moves_queue.append((1, dato_origen, dato_destino))
            return
        self.hanoi_recursivo(dato_n - 1, dato_origen, dato_destino, dato_auxiliar)
        self.moves_queue.append((dato_n, dato_origen, dato_destino))
        self.hanoi_recursivo(dato_n - 1, dato_auxiliar, dato_origen, dato_destino)

    def _clear_trace_inner(self):
        for dato_widget in self.trace_inner.winfo_children():
            dato_widget.destroy()
        self.trace_cards.clear()

    def _add_trace_card(self, dato_step_num, dato_desc, dato_a_txt, dato_b_txt, dato_c_txt, highlight=False):
        dato_card_bg = "#B3E5FC" if highlight else ("#F0F9FF" if dato_step_num % 2 == 1 else "#FFFFFF")
        dato_border_fg = "#0288D1" if highlight else "#90CAF9"

        dato_card = tk.Frame(
            self.trace_inner,
            bg=dato_card_bg,
            padx=8,
            pady=5,
            highlightbackground=dato_border_fg,
            highlightthickness=1,
        )
        dato_card.pack(fill="x", pady=2)

        dato_title_lbl = tk.Label(
            dato_card,
            text=f"Paso {dato_step_num}: {dato_desc}" if dato_step_num > 0 else f"Inicio: {dato_desc}",
            font=("TkDefaultFont", 9, "bold"),
            bg=dato_card_bg,
            fg=self.text_ink,
            anchor="w",
        )
        dato_title_lbl.pack(fill="x")

        dato_towers_lbl = tk.Label(
            dato_card,
            text=f"A:{dato_a_txt} | B:{dato_b_txt} | C:{dato_c_txt}",
            font=("TkFixedFont", 8),
            bg=dato_card_bg,
            fg="#334E68",
            anchor="w",
            wraplength=310,
            justify="left",
        )
        dato_towers_lbl.pack(fill="x")
        self.trace_cards.append((dato_card, dato_title_lbl, dato_towers_lbl))
        return dato_card

    def _fmt_stack(self, dato_stack):
        if len(dato_stack) <= 8:
            return str(dato_stack)
        return f"[{dato_stack[0]}..{dato_stack[-1]} ({len(dato_stack)}d)]"

    def _init_trace_view(self):
        self._clear_trace_inner()
        self.active_trace_idx = 0

        if self.num_disks <= 7:
            dato_sim = {
                "A": list(range(self.num_disks, 0, -1)),
                "B": [],
                "C": [],
            }
            self.trace_steps = [
                {
                    "step": 0,
                    "desc": "Estado inicial",
                    "A": self._fmt_stack(dato_sim["A"]),
                    "B": self._fmt_stack(dato_sim["B"]),
                    "C": self._fmt_stack(dato_sim["C"]),
                }
            ]
            for dato_idx, (disk, src, dst) in enumerate(self.moves_queue, start=1):
                dato_sim[dst].append(dato_sim[src].pop())
                self.trace_steps.append(
                    {
                        "step": dato_idx,
                        "desc": f"Disco {disk}: {src} -> {dst}",
                        "A": self._fmt_stack(dato_sim["A"]),
                        "B": self._fmt_stack(dato_sim["B"]),
                        "C": self._fmt_stack(dato_sim["C"]),
                    }
                )
            for dato_idx, dato_item in enumerate(self.trace_steps):
                self._add_trace_card(
                    dato_item["step"], dato_item["desc"], dato_item["A"], dato_item["B"], dato_item["C"], highlight=(dato_idx == 0)
                )
        else:
            dato_total_moves = (2 ** self.num_disks) - 1
            self.trace_steps = []
            self._add_trace_card(
                0,
                f"Inicio ({self.num_disks} discos, min {dato_total_moves} pasos)",
                self._fmt_stack(self.towers["A"]),
                "[]",
                "[]",
                highlight=True,
            )

    def _highlight_trace_step(self, dato_step_num, disk=None, src=None, dst=None):
        if self.num_disks <= 7 and 0 <= dato_step_num < len(self.trace_cards):
            dato_prev_idx = self.active_trace_idx
            if 0 <= dato_prev_idx < len(self.trace_cards):
                dato_p_card, dato_p_t, dato_p_w = self.trace_cards[dato_prev_idx]
                dato_p_bg = "#F0F9FF" if dato_prev_idx % 2 == 1 else "#FFFFFF"
                dato_p_card.config(bg=dato_p_bg, highlightbackground="#90CAF9")
                dato_p_t.config(bg=dato_p_bg)
                dato_p_w.config(bg=dato_p_bg)

            dato_card, dato_t_lbl, dato_w_lbl = self.trace_cards[dato_step_num]
            dato_card.config(bg="#B3E5FC", highlightbackground="#0288D1")
            dato_t_lbl.config(bg="#B3E5FC")
            dato_w_lbl.config(bg="#B3E5FC")
            self.active_trace_idx = dato_step_num

            self.trace_inner.update_idletasks()
            dato_frac = min(1.0, max(0.0, (dato_step_num / max(1, len(self.trace_cards))) - 0.15))
            self.trace_canvas.yview_moveto(dato_frac)
        elif disk is not None:
            if len(self.trace_cards) > 40:
                self._clear_trace_inner()
            self._add_trace_card(
                dato_step_num,
                f"Disco {disk}: {src} -> {dst}",
                self._fmt_stack(self.towers["A"]),
                self._fmt_stack(self.towers["B"]),
                self._fmt_stack(self.towers["C"]),
                highlight=True,
            )
            self.trace_inner.update_idletasks()
            self.trace_canvas.yview_moveto(1.0)

    def _append_manual_trace_card(self, dato_item):
        self._add_trace_card(
            dato_item["step"],
            dato_item["desc"],
            self._fmt_stack(dato_item["A"]),
            self._fmt_stack(dato_item["B"]),
            self._fmt_stack(dato_item["C"]),
            highlight=True,
        )
        self.trace_inner.update_idletasks()
        self.trace_canvas.yview_moveto(1.0)

    def prepare_session(self):
        if self.job_id is not None:
            try:
                self.root.after_cancel(self.job_id)
            except tk.TclError:
                pass
            self.job_id = None

        self.auto_mode = False
        self.is_animating = False
        self.victory_shown = False
        self.confetti_particles.clear()
        self.carrying_disk = None
        self.carrying_from = None
        self.dragging_with_mouse = False
        self.lifted_height = 0.0
        self.current_hop = 0.0
        self.celebrate_hop = 10.0
        self.hover_tower = None
        self.manual_history.clear()
        self.auto_btn.config(text="Auto", bg=self.accent_rose)

        try:
            dato_n = int(self.disk_var.get())
            dato_n = max(1, min(20, dato_n))
        except ValueError:
            dato_n = 3
        self.disk_var.set(dato_n)
        self.num_disks = dato_n

        self.towers = {
            "A": list(range(self.num_disks, 0, -1)),
            "B": [],
            "C": [],
        }
        self.moves_queue.clear()
        self.hanoi_recursivo(self.num_disks, "A", "B", "C")
        self.move_count = 0

        dato_total_moves = (2 ** self.num_disks) - 1
        self.counter_lbl.config(text=f"Paso: 0 / {dato_total_moves}")
        self.status_lbl.config(
            text=f"Listo en la Antartida con {self.num_disks} discos 3D (minimo {dato_total_moves} pasos)."
        )
        self.step_btn.config(state="normal")
        self.disk_spin.config(state="normal")

        self._init_trace_view()

        self.root.update_idletasks()
        dato_rod_x = self._get_rod_x()
        self.char_x = dato_rod_x[self.tower_var.get()] - 38
        self._redraw_frame()

    def toggle_auto(self):
        if self.carrying_disk is not None:
            self.status_lbl.config(text="Primero suelta el disco que llevas.")
            return

        if self.auto_mode:
            self.auto_mode = False
            self.auto_btn.config(text="Auto", bg=self.accent_rose)
            if not self.is_animating and self.moves_queue:
                self.step_btn.config(state="normal")
            return

        if not self.moves_queue and self.move_count > 0:
            self.prepare_session()

        self.auto_mode = True
        self.auto_btn.config(text="Pausar", bg="#D81B60")
        self.step_btn.config(state="disabled")
        self.disk_spin.config(state="disabled")

        if not self.is_animating:
            self.run_single_step()

    def run_single_step(self):
        if self.is_animating or not self.moves_queue or self.carrying_disk is not None:
            return

        self.is_animating = True
        self.victory_shown = False
        self.lifted_height = 0.0
        self.step_btn.config(state="disabled")
        self.disk_spin.config(state="disabled")

        disk, src, dst = self.moves_queue.pop(0)
        self.move_count += 1
        dato_total_moves = (2 ** self.num_disks) - 1
        self.counter_lbl.config(text=f"Paso: {self.move_count} / {dato_total_moves}")
        self.status_lbl.config(
            text=f"Paso {self.move_count}: El pinguino 3D lleva el disco {disk} de {src} a {dst}..."
        )
        self._highlight_trace_step(self.move_count, disk=disk, src=src, dst=dst)

        self._hop_to_tower(src, lambda: self._hop_carry_to_tower(disk, src, dst))

    def _anim_steps_and_delay(self):
        if self.auto_mode and self.num_disks >= 9:
            return 3, max(1, int(self.speed_var.get() / 80))
        if self.auto_mode and self.num_disks >= 6:
            return 6, max(4, int(self.speed_var.get() / 45))
        return 14, max(12, int(self.speed_var.get() / 30))

    def _hop_to_tower(self, dato_tower_name, dato_on_arrived):
        self.hover_tower = dato_tower_name
        dato_rod_x = self._get_rod_x()
        dato_target_x = dato_rod_x[dato_tower_name] - 38
        dato_start_x = self.char_x
        dato_steps, dato_delay = self._anim_steps_and_delay()

        def frame(dato_i):
            if dato_i <= dato_steps:
                dato_t = dato_i / dato_steps
                self.char_x = dato_start_x + (dato_target_x - dato_start_x) * dato_t
                self.hop_phase += 0.42
                dato_hop = abs(math.sin(dato_t * math.pi * 3.0)) * 21.0
                self.current_hop = dato_hop
                self.draw_scenery_and_towers()
                self.draw_character(self.char_x, self.char_y, hop_height=dato_hop, carrying=False)
                self._draw_confetti()
                self._schedule(dato_delay, lambda: frame(dato_i + 1))
            else:
                self.char_x = dato_target_x
                self.current_hop = 0.0
                self.draw_scenery_and_towers()
                self.draw_character(self.char_x, self.char_y, hop_height=0.0, carrying=False)
                self._draw_confetti()
                dato_on_arrived()

        frame(0)

    def _hop_carry_to_tower(self, disk, src, dst):
        self.hover_tower = dst
        dato_disk_h, dato_gap = self._get_disk_metrics()
        dato_rod_x = self._get_rod_x()
        dato_base_y = self._get_base_y()

        dato_src_level = len(self.towers[src]) - 1
        dato_x1, dato_y1, dato_x2, _ = self._disk_coords(disk, dato_rod_x[src], dato_base_y, dato_src_level, dato_disk_h, dato_gap)
        dato_w = dato_x2 - dato_x1

        dato_moved_disk = self.towers[src].pop()

        dato_dest_cx = dato_rod_x[dst]
        dato_dest_level = len(self.towers[dst])
        _, dato_dest_y1, _, _ = self._disk_coords(dato_moved_disk, dato_dest_cx, dato_base_y, dato_dest_level, dato_disk_h, dato_gap)

        dato_carry_y = max(24.0, self._get_rod_top_y() - 24.0)
        dato_steps, dato_delay = self._anim_steps_and_delay()

        dato_target_char_x = dato_dest_cx - 38
        dato_start_char_x = self.char_x
        dato_start_cx = dato_rod_x[src]

        def frame(dato_i):
            if dato_i <= dato_steps:
                dato_t = dato_i / dato_steps
                self.char_x = dato_start_char_x + (dato_target_char_x - dato_start_char_x) * dato_t
                self.hop_phase += 0.42
                dato_hop = abs(math.sin(dato_t * math.pi * 3.0)) * 22.0
                self.current_hop = dato_hop

                if dato_t < 0.35:
                    dato_sub_t = dato_t / 0.35
                    dato_ncx = dato_start_cx
                    dato_ny1 = dato_y1 + (dato_carry_y - dato_y1) * dato_sub_t
                elif dato_t < 0.75:
                    dato_sub_t = (dato_t - 0.35) / 0.40
                    dato_ncx = dato_start_cx + (dato_dest_cx - dato_start_cx) * dato_sub_t
                    dato_ny1 = dato_carry_y
                else:
                    dato_sub_t = (dato_t - 0.75) / 0.25
                    dato_ncx = dato_dest_cx
                    dato_ny1 = dato_carry_y + (dato_dest_y1 - dato_carry_y) * dato_sub_t

                self.draw_scenery_and_towers()
                self._paint_3d_disk_box(
                    dato_ncx - dato_w / 2, dato_ny1, dato_ncx + dato_w / 2, dato_ny1 + dato_disk_h, dato_moved_disk, is_floating=True
                )
                self.draw_character(self.char_x, self.char_y, hop_height=dato_hop, carrying=True)
                self._draw_confetti()
                self._schedule(dato_delay, lambda: frame(dato_i + 1))
            else:
                self.towers[dst].append(dato_moved_disk)
                self.hover_tower = None
                self.current_hop = 0.0
                self.celebrate_hop = 13.0
                self._play_tone(720, 50)
                self._redraw_frame()
                self.is_animating = False

                self.status_lbl.config(
                    text=f"Paso {self.move_count} | A={len(self.towers['A'])}d, B={len(self.towers['B'])}d, C={len(self.towers['C'])}d"
                )

                if not self.moves_queue:
                    self.auto_mode = False
                    self.auto_btn.config(text="Auto", bg=self.accent_rose)
                    self.step_btn.config(state="disabled")
                    self.disk_spin.config(state="normal")
                    self._trigger_victory_celebration()
                    self.status_lbl.config(
                        text=f"Felicitaciones. Completado en {self.move_count} pasos."
                    )
                elif self.auto_mode:
                    dato_pause_ms = 1 if self.num_disks >= 9 else max(60, int(self.speed_var.get() * 0.25))
                    self._schedule(dato_pause_ms, self.run_single_step)
                else:
                    self.step_btn.config(state="normal")

        frame(0)


if __name__ == "__main__":
    dato_root = tk.Tk()
    dato_app = TorresHanoiPastel3D(dato_root)
    dato_root.mainloop()