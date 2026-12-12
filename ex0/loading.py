#!/usr/bin/env python
# *************************************************************************** #
#                                                                             #
#                                                         ::::::::            #
#    loading.py                                         :+:    :+:            #
#                                                      +:+                    #
#    By: alkonsta <alkonsta@student.codam.nl>         +#+                     #
#                                                    +#+                      #
#    Created: 2026/12/11 21:00:00 by alkonsta      #+#    #+#                 #
#    Updated: 2026/12/12 14:18:06 by alkonsta      ########   odam.nl         #
#                                                                             #
# *************************************************************************** #

import importlib.util
import os


class Enums:
    RED: str = "\033[0;31m"
    GREEN: str = "\033[0;32m"
    BOLD: str = "\033[1m"
    END: str = "\033[0m"

    DESCRIPTIONS: dict[str, str] = {
            "numpy": "Numerical computation ready",
            "pandas": "Data manipulation ready"
            }


def check_deps(deps: list[str]) -> bool:
    all_installed = True
    for dep in deps:
        if importlib.util.find_spec(dep):
            try:
                module = importlib.import_module(dep)
                print((
                    f" {Enums.GREEN}[OK]{Enums.END} {dep} "
                    f"({module.__version__})"
                    ), end='')
                if dep in Enums.DESCRIPTIONS:
                    print(" -", Enums.DESCRIPTIONS[dep])
            except ImportError:
                print(f" {Enums.RED}[KO]{Enums.END} {dep}")
        else:
            print(f" {Enums.RED}[KO]{Enums.END} {dep}")
            all_installed = False
    return all_installed


def abs_pwd_file_path(file: str) -> str:
    return os.path.join(os.path.dirname(__file__), file)


def main() -> None:
    print("REAGENT STATUS:", "Loading reagents...\n")
    print("Checking dependencies:\n")
    all_installed = True
    print(f"{Enums.BOLD}pip{Enums.END}")
    with open(abs_pwd_file_path("requirements.txt"), 'r') as pip_deps:
        all_installed = check_deps(
            [x.strip().split("==")[0] for x in pip_deps]
            )
    print(f"{Enums.BOLD}Poetry{Enums.END}")
    with open(abs_pwd_file_path("pyproject.toml"), 'r') as poetry_deps:
        start_i, end_i = 0, 0
        deps = [x for x in poetry_deps]
        for i, line in enumerate(deps):
            line = line.strip()
            if not line and start_i != 0:
                end_i = i
            if line.startswith("[tool.poetry.dependencies]"):
                start_i = i + 1
        if end_i == 0:
            end_i = len(deps)
        all_installed = check_deps(
            [dep for x in deps[start_i:end_i]
             if (dep := x.split("=", 1)[0].strip()) != "python"]
            ) and all_installed
    if not all_installed:
        print((
            "\n\nInstall using pip:"
            "\n\tpip install -r requirements.txt"
            "\n\nInstall using Poetry:"
            "\n\tpoetry install"
            ))
    print((
        "\npip vs Poetry:"
        "\n  requirements.txt declares what to install;"
        " pip resolves it at install time."
        "\n  pyproject.toml declares the same constraints,"
        " and Poetry pins the resolved"
        "\n  versions in poetry.lock so every install is identical."
        ))
    if all_installed:
        print("\nAll reagents present and accounted for.")


if __name__ == "__main__":
    main()
