import shutil
import os
import glob
import sys
from git import Repo

VERSION = 1.0
HR = "-" * shutil.get_terminal_size().columns
REPO_URL = "https://github.com/godotengine/godot-syntax-themes.git"
REPO_DIR = os.path.join(os.path.dirname(__file__), "themes")
DRY_HTML_FILE = os.path.join(os.path.dirname(__file__), "../src/dry_index.html")
HTML_FILE = os.path.join(os.path.dirname(__file__), "../src/index.html")
STYLESHEET = os.path.abspath(
    os.path.join(os.path.dirname(__file__), "../src/themes.css")
)
GREEN = "\033[92m"
WARN = "\033[93m"
BLUE = "\033[94m"
ENDCOLOR = "\033[0m"


def fetch_themes():
    if os.path.exists(REPO_DIR) and os.path.isdir(REPO_DIR):
        print(
            f"{WARN}Found old themes repository at {REPO_DIR}/{ENDCOLOR}\nRemoving..."
        )
        shutil.rmtree(REPO_DIR)
        print(f"{GREEN}✔ Success{ENDCOLOR}")
    print(f"Fetching themes repository from {REPO_URL}")
    Repo.clone_from(REPO_URL, REPO_DIR)
    print(f"{GREEN}✔ Success{ENDCOLOR}")


def parse_data():
    print(f"Parsing theme files...")
    data = []
    theme_files = glob.glob(f"{REPO_DIR}/*.tet")
    for i, path in enumerate(theme_files):
        with open(path, "r") as f_tet:
            file_name = os.path.basename(path)
            data.append(
                {
                    "label": file_name.split(".")[0].replace("-", " "),
                    "file_name": file_name,
                    "css_class": f"theme-{i}",
                    "css": generate_css(f_tet),
                }
            )
    print(f"Themes ported:\t{len(data)}/{len(theme_files)}\n{HR}")
    return data


def generate_css(file):
    css = ""
    for line in file.readlines():
        res = line.replace(" ", "").strip().split("=")
        if len(res) != 2:
            continue
        name = res[0].replace("/", "__")
        value = res[1].replace('"', "")
        if name == "text_selected_color" and value[-2:] == "00":
            continue
        css += f"  --{name}: #{value};\n"
    return css


def write_data(data):
    stylesheet = ""
    options_html = ""
    for theme in data:
        stylesheet += (
            f"\n/* {theme['label']} */\n.{theme['css_class']} {{\n{theme['css']}}}"
        )
        options_html += (
            f"<option value=\"{theme['css_class']}\">{theme['label']}</option>"
        )
    print(f"Creating {BLUE}themes.css{ENDCOLOR} file...")
    with open(STYLESHEET, "w") as f_css:
        f_css.write(stylesheet)
    print(f"Creating {BLUE}index.html{ENDCOLOR} and inserting theme <option>s...")
    with open(DRY_HTML_FILE, "r") as f_html:
        modified_html = f_html.read().replace("{{options}}", options_html)
        with open(HTML_FILE, "w") as f_html:
            f_html.write(modified_html)
    print(f"{GREEN}✔ Success{ENDCOLOR}\n{HR}")


def main():
    print(f"{BLUE}{HR}\nGodot Syntax Themes Importer v{VERSION}\n{HR}{ENDCOLOR}")
    if len(sys.argv) < 2:
        fetch_themes()
    else:
        match sys.argv[1]:
            case "build":
                print(f"{WARN}[build]{ENDCOLOR} Skipping fetch step.\n{HR}")
            case _:
                raise ValueError("Unknown CLI parameter(s): " + ", ".join(sys.argv[1:]))
    data = parse_data()
    write_data(data)


main()
