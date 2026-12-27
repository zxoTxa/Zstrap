
import sys


def main():

    try:
        from .core.protect import guarded
        guarded()
    except Exception:
        pass

    if len(sys.argv) >= 3 and sys.argv[1].lstrip("-").lower() == "watcher":
        from .core.integrations import run_watcher
        run_watcher(sys.argv[2])
        sys.exit(0)

    from PySide6.QtWidgets import QApplication
    from .core.config import APP_NAME, load_settings, log, save_settings
    from .core.system import LaunchSettings
    from .ui.theme import QSS, app_icon
    from .ui.dialogs import LaunchDialog
    from .ui.main_window import Main
    import traceback
    try:
        ls = LaunchSettings(sys.argv[1:])
        s = load_settings()
        if s.get("default_launcher"):
            try:
                from .core.launch import set_default_launcher
                set_default_launcher(s, True)
                save_settings(s)
            except Exception:
                pass
        app = QApplication(sys.argv)
        app.setApplicationName(APP_NAME)
        app.setApplicationDisplayName(APP_NAME)
        app.setWindowIcon(app_icon())
        app.setStyleSheet(QSS)
        app.setQuitOnLastWindowClosed(False)
        if (ls.uri or ls.version or ls.active("player") or ls.active("nolaunch")) and not ls.active("menu"):
            dlg = LaunchDialog(s, ls)
            dlg.exec()
            return
        w = Main()
        w.show()
        sys.exit(app.exec())
    except Exception:
        log(traceback.format_exc())
        raise
