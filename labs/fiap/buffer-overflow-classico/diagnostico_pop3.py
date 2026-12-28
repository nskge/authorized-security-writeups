#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Consulta limitada ao banner de um servidor POP3 autorizado.

Abre uma conexão e lê a saudação; não envia comandos nem payloads.
"""

import argparse
import math
import socket
import sys
import time


MAX_BANNER_BYTES = 1024


def port_number(value):
    try:
        port = int(value)
    except ValueError as exc:
        raise argparse.ArgumentTypeError("a porta deve ser um inteiro") from exc
    if not 1 <= port <= 65535:
        raise argparse.ArgumentTypeError("a porta deve estar entre 1 e 65535")
    return port


def positive_timeout(value):
    try:
        timeout = float(value)
    except ValueError as exc:
        raise argparse.ArgumentTypeError("o timeout deve ser um número") from exc
    if not math.isfinite(timeout) or timeout <= 0:
        raise argparse.ArgumentTypeError("o timeout deve ser finito e positivo")
    return timeout


def read_banner(connection, timeout):
    """Limita o tamanho recebido e o tempo total da fase de leitura."""
    deadline = time.monotonic() + timeout
    data = bytearray()
    while len(data) < MAX_BANNER_BYTES:
        remaining = deadline - time.monotonic()
        if remaining <= 0:
            raise TimeoutError("tempo de leitura esgotado")
        connection.settimeout(remaining)
        chunk = connection.recv(MAX_BANNER_BYTES - len(data))
        if not chunk:
            break
        data.extend(chunk)
        if b"\n" in data:
            break
    return bytes(data).split(b"\n", 1)[0].rstrip(b"\r")


def main():
    parser = argparse.ArgumentParser(
        description="Consulta apenas o banner POP3 de um servidor autorizado."
    )
    parser.add_argument("--host", required=True, help="endereço do servidor do laboratório")
    parser.add_argument("--port", type=port_number, default=110, help="porta TCP (padrão: 110)")
    parser.add_argument(
        "--timeout", type=positive_timeout, default=5.0,
        help="timeout de conexão e limite da fase de leitura, em segundos (padrão: 5)",
    )
    args = parser.parse_args()

    try:
        with socket.create_connection((args.host, args.port), timeout=args.timeout) as connection:
            banner = read_banner(connection, args.timeout)
    except (OSError, UnicodeError) as exc:
        print("[erro] Falha na consulta: {}".format(ascii(str(exc))), file=sys.stderr)
        return 1

    if not banner:
        print("[erro] O servidor encerrou a conexão sem fornecer um banner.", file=sys.stderr)
        return 1

    print("[banner] {}".format(ascii(banner.decode("utf-8", errors="backslashreplace"))))
    print("[protocolo] Prefixo +OK: {}".format("sim" if banner.startswith(b"+OK") else "não"))
    print("[nota] O banner não comprova versão nem vulnerabilidade.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
