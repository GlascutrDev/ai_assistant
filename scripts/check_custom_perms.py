#!/usr/bin/env python3
"""Pre-commit check: this app must not ship role permissions.

Custom DocPerm rows in a customization export or in fixtures overwrite the
permissions that site admins set. This check:
- empties `custom_perms` in every `<module>/custom/*.json` export by itself,
- blocks on `Custom DocPerm` in `hooks.py` fixtures, which you must edit.

Usage: check_custom_perms.py [repo_root]
"""

import ast
import json
import sys
from pathlib import Path

DOCTYPE = "Custom DocPerm"
FIXTURE_CALLS = {"append", "extend", "insert"}


class CustomPermsCheck:
	def __init__(self, root: Path):
		self.root = root
		self.cleaned: list[tuple[Path, int]] = []
		self.hook_hits: list[tuple[Path, int]] = []

	def run(self) -> int:
		for path in sorted(self.root.glob("*/*/custom/*.json")):
			self.clean_export(path)
		for path in sorted(self.root.glob("*/hooks.py")):
			self.scan_hooks(path)
		self.report()
		return 1 if self.cleaned or self.hook_hits else 0

	def clean_export(self, path: Path):
		text = path.read_text(encoding="utf-8")
		data = json.loads(text)
		perms = data.get("custom_perms") if isinstance(data, dict) else None
		if not perms:
			return

		data["custom_perms"] = []
		path.write_text(dump_like_frappe(data, text.endswith("\n")), encoding="utf-8")
		self.cleaned.append((path, len(perms)))

	def scan_hooks(self, path: Path):
		tree = ast.parse(path.read_text(encoding="utf-8"), filename=str(path))
		for node in ast.walk(tree):
			for expr in fixture_exprs(node):
				for sub in ast.walk(expr):
					if isinstance(sub, ast.Constant) and sub.value == DOCTYPE:
						self.hook_hits.append((path, sub.lineno))

	def report(self):
		if self.cleaned:
			print("Removed Custom DocPerm rows from customization exports:")
			for path, count in self.cleaned:
				print(f"  {self.rel(path)}: custom_perms ({count} rows) -> []")
			print("  Review and `git add` these files, then commit again.\n")

		if self.hook_hits:
			print(f"'{DOCTYPE}' is in fixtures. Remove it by hand:")
			for path, line in self.hook_hits:
				print(f"  {self.rel(path)}:{line}")
			print("  Also delete any exported fixtures/custom_docperm.json.\n")

	def rel(self, path: Path) -> str:
		return str(path.relative_to(self.root))


def fixture_exprs(node: ast.AST) -> list[ast.AST]:
	"""Expressions that add to `fixtures`: `=`, `+=`, `: list =`, `.append(...)`."""
	if isinstance(node, ast.Assign) and any(is_fixtures(t) for t in node.targets):
		return [node.value]
	if isinstance(node, ast.AugAssign | ast.AnnAssign) and is_fixtures(node.target):
		return [node.value] if node.value else []
	if (
		isinstance(node, ast.Call)
		and isinstance(node.func, ast.Attribute)
		and node.func.attr in FIXTURE_CALLS
		and is_fixtures(node.func.value)
	):
		return node.args
	return []


def is_fixtures(node: ast.AST) -> bool:
	return isinstance(node, ast.Name) and node.id == "fixtures"


def dump_like_frappe(data: dict, trailing_newline: bool) -> str:
	# Same options as frappe.as_json, so the diff shows only the removed rows.
	text = json.dumps(data, indent=1, sort_keys=True, separators=(",", ": "), ensure_ascii=False)
	return text + "\n" if trailing_newline else text


if __name__ == "__main__":
	root = Path(sys.argv[1]) if len(sys.argv) > 1 else Path(__file__).resolve().parent.parent
	sys.exit(CustomPermsCheck(root.resolve()).run())
