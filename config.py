# config.py
import customtkinter as ctk
import os
import json
import sys
import logging
import platform
import pyttsx3
import threading
from PySide6.QtWidgets import QApplication, QMainWindow
from version import (__version__, __title__,
                     __lower_title__, __binary_name__,
                     __author__, __description__)
from src.utils.load import (load_prompts,
                                 load_settings,
                                 load_context,
                                 load_data_path,
                                 load_ollama_sh,
                                 load_docker_debian,
                                 load_docker_ubuntu,
                                 load_docker_windows,
                                 load_kokoro_windows,
                                 load_tools)


class Globs:
    """Class to store global variables"""
    def __init__(self):
        """Initializes settings variables from refresh_globs."""

        # Information loaded from files
        self.all_prompts = load_prompts()
        self.ollama_sh = load_ollama_sh()
        self.docker_debian = load_docker_debian()
        self.docker_ubuntu = load_docker_ubuntu()
        self.docker_windows = load_docker_windows()
        self.kokoro_windows = load_kokoro_windows()
        self.refresh_globs()

        # App Path
        self.app_type = None
        self.app_path = get_executable_path()

        # Current Version
        self.current_version = __version__
        self.latest_version = None
        self.ollama_version = None
        self.docker_version = None

        # Other Info
        self.title = __title__
        self.lower_title = __lower_title__
        self.binary_name = __binary_name__
        self.author = __author__
        self.desciption = __description__

        # PySide6 Widgets
        self.app = QApplication(sys.argv)
        self.window = QMainWindow()
        self.sidebar_animation = None
        self.windows_checkbox = None
        self.githuck_check_checkbox = None
        self.beta_checkbox = None
        self.dim_overlay = None
        self.changelog_panel = None
        self.settings_panel = None
        self.about_panel = None
        self.report_panel = None
        self.logging_level_box = None
        self.chat_content = None
        self.sidebar_is_open = None
        self.generate_titles_checkbox = None
        self.attach_button = None
        self.tts_button = None
        self.password_generator_checkbox = None
        self.ignore_vram_checkbox = None
        self.chat_main_layout = None
        self.chat_column = None
        self.render_bubbles_checkbox = None
        self.chat_scroll_area = None
        self.auto_scroll_checkbox = None
        self.search_wikipedia_checkbox = None

        # Thread Locks
        self.speaking_lock = threading.Lock()
        self.prompt_lock = threading.Lock()

        # Tkinter Vars
        self.theme_var = None
        self.logging_var = None
        self.tts_var = None
        self.kokoro_active_voice_var = None
        self.default_active_voice_var = None
        self.tts_source_var = None
        self.save_chats_var = None
        self.sink_var = None
        self.github_check_var = None
        self.language_var = None
        self.ollama_chat_path_var = None
        self.ollama_context_path_var = None
        self.ollama_title_path_var = None
        self.enable_context_var = None
        self.generate_titles_var = None
        self.beta_var = None
        self.dynamic_window_size_var = None
        self.legacy_mode_var = None

        # Custom Tkinter Widgets
        self.send_button = None
        self.file_button = None

        # UI variables
        self.root = ctk.CTk(className="pearl-gui")
        self.app_title = "Pearl at your service!"
        self.startup_root = None
        self.ui_elements = None
        self.attach_tip = None
        self.widget_rows = []
        self.hamburger = None
        self.input_box = None
        self.chat_frame = None

        # Wizard Buttons
        self.ollama_interactive_download_button = None
        self.ollama_web_download_button = None
        self.docker_interactive_download_button = None
        self.docker_web_download_button = None
        self.kokoro_interactive_download_button = None
        self.kokoro_web_download_button = None

        # Icons
        self.logo = None
        self.hamburger_icon = None
        self.settings_icon = None
        self.new_chat_icon = None
        self.send_icon = None
        self.stop_icon = None
        self.attach_icon = None
        self.bug_icon = None
        self.delete_icon = None
        self.chat_icon = None
        self.chats_icon = None
        self.curve_up_icon = None
        self.location_icon = None
        self.ollama_icon = None
        self.phone_icon = None
        self.sound_high_icon = None
        self.sound_low_icon = None
        self.speaker_icon = None
        self.theme_icon = None
        self.preferences_icon = None
        self.chats_icon = None
        self.config_icon = None
        self.notification_icon = None
        self.docker_icon = None
        self.kokoro_icon = None
        self.en_language_icon = None
        self.pearl_icon = None
        self.no_sound_icon = None
        self.stats_icon = None
        self.operations_icon = None
        self.title_icon = None
        self.windows_icon = None
        self.note_icon = None
        self.github_icon = None
        self.github_light_icon = None
        self.codeberg_icon = None

        # Pages
        self.main_frame = None
        self.chat_page = None
        self.setup_page = None
        self.settings_page = None
        self.tabview = None
        self.model_tree = None
        self.changelog = None
        self.sidebar = None
        self.top_bar = None

        # Miscellaneous
        self.active_prompt = "Assistant"
        self.assistant_label = None
        self.theme_path = None
        self.theme_dict = None
        self.last_message_time = 0.0
        self.context_length = 2048
        self.thinking = False
        self.available_tools = None

        # Tooltips
        self.ollama_web_download_tooltip = None
        self.ollama_interactive_download_tooltip = None
        self.docker_web_download_tooltip = None
        self.docker_interactive_download_tooltip = None
        self.kokoro_download_tooltip = None

        # Chat Variables
        self.chat_history = []
        self.system_prompt = self.all_prompts[f"{self.active_prompt}"]["prompt"]
        self.chat_history.append({"role": "system",
                                  "content":
                                  self.all_prompts.get(self.active_prompt,
                                                       {}).get("prompt", "")})
        self.chat_message = None
        self.assistant_message = ""
        self.file_attachment = None
        self.attachment_path = None
        self.image_attachment = None
        self.markdown_components = ["***", "___", "**", "__", "~~", "#####", "####", "###"]
        self.conversation_history = []
        self.conversation_id = None
        self.created_at = None
        self.message_start_time = None
        self.message_end_time = None
        self.chat_count = 0

        # Flags
        self.ollama_active = None
        self.docker_active = None
        self.kokoro_active = None
        self.ram_found = None
        self.cpu_found = None
        self.gpu_found = None
        self.sidebar_open = False
        self.is_new_conversation = True
        self.still_streaming = False
        self.is_speaking = False
        self.new_chat = True
        self.context_warning = True

        # Sound
        self.source_options = ["Default"]
        self.speakers_frame = None
        self.engine = pyttsx3.init()
        self.sink_list = None

        # Miscellaneous Variables
        self.icon = None
        self.cancel_event = None
        self.current_response_id = None
        self.os_name = platform.system()

        # Updater
        self.update_downloaded = None
        self.update_path = None

    def refresh_globs(self):
        """Reloads all settings from disk and updates the class."""
        settings = load_settings()
        tools = load_tools()

        self.all_prompts = load_prompts()
        self.all_context = load_context()

        # Variables from settings
        self.active_model = settings.get("active_model", "llama3.2:3b")
        self.kokoro_active_voice = settings.get("kokoro_active_voice", "af_heart")
        self.default_active_voice = settings.get("default_active_voice", "")
        self.tts_enabled = settings.get("tts_enabled", False)
        self.tts_source = settings.get("tts_source", "default")
        self.dynamic_mode = settings.get("dynamic_mode", False)
        self.active_theme = settings.get("active_theme", "cosmic_sky")
        self.logging_level = settings.get("logging_level", "INFO")
        self.save_chats = settings.get("save_chats", False)
        self.default_sink = settings.get("default_sink", "Default")
        self.context_model = settings.get("context_model", "llama3.2:3b")
        self.saved_width = settings.get("saved_width", 850)
        self.saved_height = settings.get("saved_height", 850)
        self.saved_x = settings.get("saved_x", -1)
        self.saved_y = settings.get("saved_y", -1)
        self.github_check = settings.get("github_check", False)
        self.beta = settings.get("beta", False)
        self.language = settings.get("language", "English")
        self.ollama_chat_path = settings.get("ollama_chat_path", "http://localhost:11434/")
        self.ollama_context_path = settings.get("ollama_context_path", "http://localhost:11434/")
        self.ollama_title_path = settings.get("ollama_title_path", "http://localhost:11434/")
        self.enable_context = settings.get("enable_context", True)
        self.generate_titles = settings.get("generate_titles", True)
        self.title_gen_model = settings.get("title_gen_model", "llama3.2:3b")
        self.dynamic_window_size = settings.get("dynamic_window_size", True)
        self.legacy_mode = settings.get("legacy_mode", False)
        self.previous_version = settings.get("previous_version", "0.1.0")
        self.ignore_vram = settings.get("ignore_vram", False)
        self.render_bubbles = settings.get("render_bubbles", False)
        self.auto_scroll = settings.get("auto_scroll", True)

        # Variables from tools
        self.password_generator = tools.get("password_generator", False)
        self.search_wikipedia = tools.get("search_wikipedia", False)


def apply_theme(name: str) -> None:
    """Loads the user's chosen theme and applies it to ctk widgets."""
    try:
        globs.theme_path = os.path.normpath(
            os.path.join(load_data_path(direct="config"),
                         f"themes/{globs.active_theme}.json"))
        try:
            with open(globs.theme_path, 'r') as f:
                globs.theme_dict = json.load(f)
        except:
            logging.warning(f"Unable to load theme into dictionary.")
        ctk.set_default_color_theme(globs.theme_path)
        logging.debug(f"CTk theme found at: {globs.theme_path}")
    except Exception as e:
        logging.warning(f"Could not retrieve CTk active theme due to: {e}")


def get_executable_path():
    """Get the correct path to the app file."""
    
    script_path = os.path.abspath(sys.argv[0])

    # Check if AppImage
    if 'APPIMAGE' in os.environ:
        print(f"Path to executable (AppImage): {os.environ['APPIMAGE']}")
        return os.environ['APPIMAGE']
    
    # Check if .deb
    elif script_path.startswith("/usr/bin/pearl") or script_path.startswith("/usr/local/bin/pearl"):
        print(f"Path to executable (.deb/system): {os.path.realpath(sys.executable)} | Path to script: {script_path}")
        return script_path

    # Check if running as an .exe
    elif platform.platform().startswith("Windows") and ('onefile' in sys.executable.lower() or '_MEIPASS' in sys.executable):
        print(f"Path to executable (frozen / Inno Setup): {sys.executable} | Path to Script: {script_path}")
        return script_path
    
    # Fallback to Development Mode
    else:
        print(f"Path to executable: {script_path}")
        return [sys.executable, script_path]

globs = Globs()
