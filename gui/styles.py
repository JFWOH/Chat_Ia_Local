"""
Modern UI Styles for Local AI Chat Application
"""

# Color Palette - Modern Dark Theme
COLORS = {
    # Primary colors
    "primary": "#4299e1",
    "primary_hover": "#3182ce",
    "primary_dark": "#2b6cb0",
    
    # Background colors
    "bg_dark": "#1a202c",
    "bg_medium": "#2d3748",
    "bg_light": "#4a5568",
    "bg_lighter": "#718096",
    
    # Text colors
    "text_primary": "#f7fafc",
    "text_secondary": "#e2e8f0",
    "text_muted": "#a0aec0",
    "text_timestamp": "#718096",
    
    # Status colors
    "success": "#68d391",
    "success_hover": "#48bb78",
    "warning": "#ed8936",
    "warning_hover": "#dd6b20",
    "error": "#e53e3e",
    "error_hover": "#c53030",
    "info": "#4299e1",
    "info_hover": "#3182ce",
    
    # Special colors
    "code_bg": "#2d3748",
    "code_text": "#68d391",
    "highlight": "#4a5568",
    "border": "#1a202c",
    
    # System message colors
    "system_bg": "#2c5282",
    "system_text": "#bee3f8",
    
    # User message colors
    "user_bg": "#2d3748",
    "user_text": "#e2e8f0",
    
    # Assistant message colors
    "assistant_bg": "#1a202c",
    "assistant_text": "#f7fafc"
}

# Typography
FONTS = {
    "title": ("Segoe UI", 24, "bold"),
    "subtitle": ("Segoe UI", 16, "bold"),
    "body": ("Segoe UI", 11),
    "body_bold": ("Segoe UI", 11, "bold"),
    "caption": ("Segoe UI", 9),
    "code": ("Consolas", 10),
    "button": ("Segoe UI", 11, "bold"),
    "input": ("Segoe UI", 12)
}

# Spacing
SPACING = {
    "xs": 5,
    "sm": 10,
    "md": 15,
    "lg": 20,
    "xl": 30,
    "xxl": 40
}

# Border radius
BORDER_RADIUS = {
    "sm": 4,
    "md": 6,
    "lg": 8,
    "xl": 12
}

# Button styles
BUTTON_STYLES = {
    "primary": {
        "fg_color": COLORS["primary"],
        "hover_color": COLORS["primary_hover"],
        "text_color": COLORS["text_primary"],
        "font": FONTS["button"],
        "corner_radius": BORDER_RADIUS["md"]
    },
    "secondary": {
        "fg_color": COLORS["bg_light"],
        "hover_color": COLORS["bg_lighter"],
        "text_color": COLORS["text_primary"],
        "font": FONTS["button"],
        "corner_radius": BORDER_RADIUS["md"]
    },
    "success": {
        "fg_color": COLORS["success"],
        "hover_color": COLORS["success_hover"],
        "text_color": COLORS["text_primary"],
        "font": FONTS["button"],
        "corner_radius": BORDER_RADIUS["md"]
    },
    "error": {
        "fg_color": COLORS["error"],
        "hover_color": COLORS["error_hover"],
        "text_color": COLORS["text_primary"],
        "font": FONTS["button"],
        "corner_radius": BORDER_RADIUS["md"]
    }
}

# Input styles
INPUT_STYLES = {
    "fg_color": COLORS["bg_medium"],
    "border_color": COLORS["border"],
    "text_color": COLORS["text_primary"],
    "font": FONTS["input"],
    "corner_radius": BORDER_RADIUS["md"]
}

# Frame styles
FRAME_STYLES = {
    "main": {
        "fg_color": COLORS["bg_medium"],
        "corner_radius": BORDER_RADIUS["xl"]
    },
    "chat": {
        "fg_color": COLORS["bg_dark"],
        "corner_radius": BORDER_RADIUS["lg"]
    },
    "control": {
        "fg_color": COLORS["bg_light"],
        "corner_radius": BORDER_RADIUS["lg"]
    },
    "input": {
        "fg_color": COLORS["bg_light"],
        "corner_radius": BORDER_RADIUS["lg"]
    }
}

# Chat message styles
MESSAGE_STYLES = {
    "user": {
        "background": COLORS["user_bg"],
        "foreground": COLORS["user_text"],
        "lmargin1": 20,
        "lmargin2": 20,
        "rmargin": 20,
        "spacing1": 10,
        "spacing3": 10
    },
    "assistant": {
        "background": COLORS["assistant_bg"],
        "foreground": COLORS["assistant_text"],
        "lmargin1": 20,
        "lmargin2": 20,
        "rmargin": 20,
        "spacing1": 10,
        "spacing3": 10
    },
    "system": {
        "background": COLORS["system_bg"],
        "foreground": COLORS["system_text"],
        "lmargin1": 20,
        "lmargin2": 20,
        "rmargin": 20,
        "spacing1": 10,
        "spacing3": 10
    }
}

# Icons
ICONS = {
    "user": "👤",
    "assistant": "🤖",
    "system": "⚙️",
    "voice": "🎤",
    "stop": "⏹",
    "send": "➤",
    "export": "📄",
    "clear": "🗑️",
    "online": "●",
    "offline": "○"
}

# Welcome message template
WELCOME_MESSAGE = """
╔══════════════════════════════════════════════════════════════╗
║                    Welcome to Local AI Chat                  ║
║                                                              ║
║  🤖 Available Models:                                        ║
║     • phi3-mini:latest - Fast and efficient                 ║
║     • phi3:latest - Balanced performance                    ║
║     • deepseek-coder:6.7b - Specialized in coding           ║
║     • qwen2.5:latest - Advanced reasoning                   ║
║                                                              ║
║  💡 Features:                                                ║
║     • Real-time streaming responses                         ║
║     • Voice input support                                   ║
║     • Semantic caching for faster responses                ║
║     • PDF export functionality                              ║
║                                                              ║
║  🎯 Start by typing your message below!                     ║
╚══════════════════════════════════════════════════════════════╝
"""

def apply_button_style(widget, style_name):
    """Apply predefined button style to widget"""
    if style_name in BUTTON_STYLES:
        style = BUTTON_STYLES[style_name]
        widget.configure(**style)

def apply_frame_style(widget, style_name):
    """Apply predefined frame style to widget"""
    if style_name in FRAME_STYLES:
        style = FRAME_STYLES[style_name]
        widget.configure(**style)

def apply_input_style(widget):
    """Apply predefined input style to widget"""
    widget.configure(**INPUT_STYLES)
