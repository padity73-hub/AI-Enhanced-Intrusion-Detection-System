import os
import runpy


BASE_DIR = os.path.dirname(os.path.abspath(__file__))
APP_DIR = os.path.join(BASE_DIR, "CYBER_SECURITY_PROJECT_MAIN")

os.chdir(APP_DIR)
runpy.run_path(os.path.join(APP_DIR, "app.py"), run_name="__main__")
