#!/usr/bin/env python
# *************************************************************************** #
#                                                                             #
#                                                         ::::::::            #
#    oracle.py                                          :+:    :+:            #
#                                                      +:+                    #
#    By: alkonsta <alkonsta@student.codam.nl>         +#+                     #
#                                                    +#+                      #
#    Created: 2026/12/12 14:39:19 by alkonsta      #+#    #+#                 #
#    Updated: 2026/12/12 20:27:02 by alkonsta      ########   odam.nl         #
#                                                                             #
# *************************************************************************** #

import os
from dotenv import load_dotenv


env_keys = [
    "MATRIX_MODE",
    "DATABASE_URL",
    "API_KEY",
    "LOG_LEVEL",
    "ZION_ENDPOINT"
    ]


def curr_dir_file(file: str) -> str:
    return os.path.join(os.path.dirname(__file__), file)


def values_from_env() -> dict[str, str]:
    env_vars = os.environ
    res = {var: env_vars[var] for var in env_keys if var in env_vars}
    return res


def main() -> None:
    print("ORACLE STATUS: Consulting the configuration...\n")
    if not load_dotenv():
        print((
                "No .env file found!"
                "\n\nInstructions:"
                "\n\n1. Copy the example file:"
                f"\n\ncp example.env .env"
                "\n\n2. Set the values in the .env file"
                f"\n\n{"=\n".join(env_keys)}="
                f"\n\n3. Run (and override values)"
                "\n\nMATRIX_MODE=production python oracle.py\n"
                ))
        return
    else:
        print("Configuration loaded:")
        env_values = values_from_env()
        for env in env_keys:
            print()

if __name__ == "__main__":
    main()
