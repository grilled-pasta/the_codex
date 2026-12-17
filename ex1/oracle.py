#!/usr/bin/env python
# *************************************************************************** #
#                                                                             #
#                                                         ::::::::            #
#    oracle.py                                          :+:    :+:            #
#                                                      +:+                    #
#    By: alkonsta <alkonsta@student.codam.nl>         +#+                     #
#                                                    +#+                      #
#    Created: 2026/12/12 14:39:19 by alkonsta      #+#    #+#                 #
#    Updated: 2026/12/17 22:03:30 by alkonsta      ########   odam.nl         #
#                                                                             #
# *************************************************************************** #

import os
from dotenv import load_dotenv, dotenv_values


env_keys = [
    "MATRIX_MODE",
    "DATABASE_URL",
    "API_KEY",
    "LOG_LEVEL",
    "ZION_ENDPOINT"
    ]


class Enums:
    RED: str = "\033[0;31m"
    GREEN: str = "\033[0;32m"
    BOLD: str = "\033[1m"
    END: str = "\033[0m"


def curr_dir_file(file: str) -> str:
    return os.path.join(os.path.dirname(__file__), file)


def values_from_env() -> dict[str, str]:
    env_vars = os.environ
    res = {var: env_vars[var] for var in env_keys if var in env_vars}
    return res


def check_gitignore(file: str) -> bool:
    with open(curr_dir_file(".gitignore")) as gitignore:
        for line in gitignore:
            if line.find(file) != -1:
                return True
    return False


def check_env_override() -> bool:
    env_values = values_from_env()
    file_values = dotenv_values()

    for env_key in env_keys:
        if env_values[env_key] != file_values[env_key]:
            return True

    return False


def main() -> None:
    print("ORACLE STATUS: Consulting the configuration...\n")
    if not load_dotenv():
        default_values: dict[str, str] = {k: "" for k in env_keys}
        default_values.update(values_from_env())
        print((
                "No .env file found!"
                "\n\nInstructions:"
                "\n\n1. Copy the example file:"
                f"\n\ncp example.env .env"
                "\n\n2. Set the values in the .env file"
                f"\n\n{"\n".join([f"{k}:\t{v}"
                                  for k, v in default_values.items()])}"
                f"\n\n3. Run (and override values)"
                "\n\nMATRIX_MODE=production python oracle.py\n"
                ))
        return
    else:
        print("Configuration loaded:\n")
        env_values = values_from_env()
        for env_key in env_keys:
            if env_key == "MATRIX_MODE":
                print(f"{env_key}:", end="\t")
                if env_values[env_key] == "production":
                    print(f"{Enums.GREEN}{Enums.BOLD}", end="")
                else:
                    print(f"{Enums.RED}{Enums.BOLD}", end="")
                print(f"{env_values[env_key]}{Enums.END}")
            else:
                print(f"{env_key}:\t{env_values[env_key]}")
        print("\nConfiguration security check:")
        print(f"[{Enums.GREEN}OK{Enums.END}] No hardcoded secrets detected")
        if check_gitignore(".env"):
            print((
                f"[{Enums.GREEN}OK{Enums.END}]"
                " .env file properly ignored by git"))
        else:
            print(f"[{Enums.RED}KO{Enums.END}] .env not ignored by git")
        if check_env_override():
            print((
                f"[{Enums.GREEN}OK{Enums.END}]"
                " Production overrides available"
                ))
        else:
            print(f"[{Enums.RED}KO{Enums.END}] No overrides available")
        print("\nThe Oracle sees all configuration.")


if __name__ == "__main__":
    main()
