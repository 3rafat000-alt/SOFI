#!/usr/bin/env python3
"""Validate SOFI's institutional baseline using only the Python standard library."""
import json, pathlib, sys
root=pathlib.Path(__file__).resolve().parents[1]
required=["README.md","AGENTS.md","opencode.json","docs/START-HERE.md","docs/architecture/operating-model.md","docs/architecture/runtime-blueprint.md","docs/governance/git-and-jj.md","docs/governance/security-and-trust.md","docs/engineering/quality-engineering.md","docs/learning/continuous-learning.md","policies/agent-contract.md","policies/definition-of-ready.md","policies/definition-of-done.md","policies/quality-gates.md","schemas/task.schema.json","schemas/evidence.schema.json"]
errors=[]
for rel in required:
 if not (root/rel).is_file(): errors.append("Missing required file: "+rel)
for rel in ["opencode.json","schemas/task.schema.json","schemas/evidence.schema.json"]:
 p=root/rel
 if p.is_file():
  try: json.loads(p.read_text(encoding="utf-8"))
  except Exception as e: errors.append(f"Invalid JSON {rel}: {e}")
roles=list((root/"agents/roles").glob("*.md")) if (root/"agents/roles").exists() else []
if len(roles)<10: errors.append(f"Expected at least 10 role profiles; found {len(roles)}")
for p in root.rglob("*"):
 if p.is_file() and ".git" not in p.parts and (p.name==".env" or p.suffix in {".pem",".key"}): errors.append("Potential secret file: "+str(p.relative_to(root)))
if errors:
 print("SOFI VALIDATION: FAIL"); print("\n".join("- "+e for e in errors)); sys.exit(1)
print("SOFI VALIDATION: PASS"); print(f"Required files: {len(required)}; role profiles: {len(roles)}")
