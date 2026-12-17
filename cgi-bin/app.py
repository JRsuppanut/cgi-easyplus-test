#!/usr/bin/env python3
import os
from urllib.parse import parse_qs

params = parse_qs(os.environ.get("QUERY_STRING", ""))

try:
    x = float(params.get("x", [""])[0])
    y = float(params.get("y", [""])[0])
    body = f"{x:g} + {y:g} = {x + y:g}"
except ValueError:
    body = "Error: invalid number"

print("Content-Type: text/plain; charset=utf-8")
print()
print(body)