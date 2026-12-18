#!/usr/bin/env python3
"""tools/check_creation_numbers.py (C2a + C2a R2)

Fails (non-zero exit, names the line) if any creation number lives
outside the register. Three levels are covered:

1. Function bodies of in-scope creation functions (module-level
   functions + FighterGenerator and WorldInitializer methods).
2. Module-level assignments in world_init.py whose rhs carries a
   numeric literal AND whose target symbol is read by any in-scope
   function.
3. Class-level assignments (same rule, same set of reader functions).

For every scanned statement a numeric literal that isn't 0 or 1 is a
FAIL. 0 and 1 are allowed per spec ("0, 1 and index arithmetic").

Readers are detected statically — a Name load whose id matches an
assigned symbol — so a function that does `x = WEIGHT_CLASS_RANGES[k]`
is treated as a reader of `WEIGHT_CLASS_RANGES`.

Usage:
    PYTHONHASHSEED=0 python3 tools/check_creation_numbers.py
"""
from __future__ import annotations
import ast
import sys
from pathlib import Path

REPO = Path(__file__).resolve().parent.parent
WEB = REPO / "cage_dynasty_web"
WORLD_INIT = WEB / "world_init.py"
sys.path.insert(0, str(WEB))
import creation_bands as _cb  # noqa: E402


# Function + optional class qualifier. (class_name or None, func_name).
IN_SCOPE = {
    (None, "_draw_non_k_age_normal"),
    (None, "calculate_starting_popularity"),
    (None, "draw_k"),
    (None, "draw_g"),
    ("FighterGenerator", "generate_country"),
    ("FighterGenerator", "generate_name"),
    ("FighterGenerator", "_phase_b_class_offsets"),
    ("FighterGenerator", "_phase_b_pick_template"),
    ("FighterGenerator", "_phase_b_apply_template"),
    ("FighterGenerator", "_phase_b_validate_fighter"),
    ("FighterGenerator", "generate_attributes"),
    ("FighterGenerator", "generate_fighter"),
    ("FighterGenerator", "_phase_b_derive_style"),
    ("WorldInitializer", "generate_fighters"),
    ("WorldInitializer", "_spawn_replacement_prospect"),
    ("WorldInitializer", "_place_prospect_in_camp"),
    ("WorldInitializer", "_add_fighter_to_state"),
}

ALLOWED = {0, 1}
REG_NAMED_ENTRIES = sum(1 for name in dir(_cb) if not name.startswith("_"))


def _collect_funcs(tree):
    """Yield (class_name|None, FunctionDef) for every defined function."""
    for mod_node in tree.body:
        if isinstance(mod_node, ast.FunctionDef):
            yield None, mod_node
        elif isinstance(mod_node, ast.ClassDef):
            for class_node in mod_node.body:
                if isinstance(class_node, ast.FunctionDef):
                    yield mod_node.name, class_node


def _collect_module_assignments(tree):
    """Yield (name, assign_node) for module-level `name = ...` assignments."""
    for node in tree.body:
        if isinstance(node, ast.Assign):
            for t in node.targets:
                if isinstance(t, ast.Name):
                    yield t.id, node


def _collect_class_assignments(tree):
    """Yield (class_name, name, assign_node) for class-body `name = ...`."""
    for mod_node in tree.body:
        if isinstance(mod_node, ast.ClassDef):
            for c in mod_node.body:
                if isinstance(c, ast.Assign):
                    for t in c.targets:
                        if isinstance(t, ast.Name):
                            yield mod_node.name, t.id, c


class _NameLoadVisitor(ast.NodeVisitor):
    """Collect every Name-load id inside a subtree."""
    def __init__(self):
        self.names = set()
    def visit_Name(self, node):
        if isinstance(node.ctx, ast.Load):
            self.names.add(node.id)


class LitWalker(ast.NodeVisitor):
    """Collect numeric literal VALUES inside a subtree (including lambdas)."""

    def __init__(self):
        self.hits = []

    def visit_UnaryOp(self, node):
        if (isinstance(node.op, ast.USub)
                and isinstance(node.operand, ast.Constant)
                and isinstance(node.operand.value, (int, float))
                and not isinstance(node.operand.value, bool)):
            self.hits.append((node.lineno, node.col_offset, -node.operand.value))
            return
        self.generic_visit(node)

    def visit_Constant(self, node):
        v = node.value
        if isinstance(v, (int, float)) and not isinstance(v, bool):
            self.hits.append((node.lineno, node.col_offset, v))


def main() -> int:
    src = WORLD_INIT.read_text()
    tree = ast.parse(src)

    # 1. Collect names reachable from any in-scope function (static read set).
    in_scope_funcs = []
    for class_name, fn in _collect_funcs(tree):
        if (class_name, fn.name) in IN_SCOPE:
            in_scope_funcs.append((class_name, fn))

    read_symbols = set()
    for _, fn in in_scope_funcs:
        v = _NameLoadVisitor()
        for stmt in fn.body:
            v.visit(stmt)
        read_symbols |= v.names

    # 2. Module-level assignments whose target is read by an in-scope function.
    module_assigns = []
    for name, node in _collect_module_assignments(tree):
        if name in read_symbols:
            module_assigns.append((name, node))

    # 3. Class-level assignments whose target is read by an in-scope method
    # (or by a method in the same class, which itself may be in-scope).
    class_assigns = []
    for cls_name, name, node in _collect_class_assignments(tree):
        # A class attribute X is read by a method as `cls.X`, `self.X`, or inside
        # the same class via `X` directly. Only pursue when the class is one we
        # care about; check that the attribute name actually appears somewhere
        # in any in-scope reader (as a Name load or Attribute load).
        if _symbol_referenced_in_scope(tree, name):
            class_assigns.append((cls_name, name, node))

    found = []

    # 1. function bodies (same as C2a but with lambda coverage via LitWalker.generic_visit)
    for class_name, fn in in_scope_funcs:
        walker = LitWalker()
        for stmt in fn.body:
            walker.visit(stmt)
        for lineno, col, value in walker.hits:
            if value in ALLOWED:
                continue
            found.append({
                "where": f"function {class_name or '<module>'}.{fn.name}",
                "line": lineno,
                "col": col,
                "value": value,
            })

    # 2. module-level assignments
    for name, node in module_assigns:
        walker = LitWalker()
        walker.visit(node.value)
        for lineno, col, value in walker.hits:
            if value in ALLOWED:
                continue
            found.append({
                "where": f"module assign {name}",
                "line": lineno,
                "col": col,
                "value": value,
            })

    # 3. class-level assignments
    for cls_name, name, node in class_assigns:
        walker = LitWalker()
        walker.visit(node.value)
        for lineno, col, value in walker.hits:
            if value in ALLOWED:
                continue
            found.append({
                "where": f"class assign {cls_name}.{name}",
                "line": lineno,
                "col": col,
                "value": value,
            })

    if found:
        print(f"check_creation_numbers: FAIL — {len(found)} literal(s) not in register:",
              file=sys.stderr)
        for hit in found:
            print(f"  {hit['where']}  world_init.py:{hit['line']}:{hit['col']+1}  "
                  f"literal {hit['value']!r} is not in creation_bands and is not 0/1.",
                  file=sys.stderr)
        return 1

    print(f"check_creation_numbers: PASS — every in-scope numeric literal is "
          f"0 or 1. Register: {REG_NAMED_ENTRIES} named entries.")
    return 0


def _symbol_referenced_in_scope(tree, name: str) -> bool:
    """True if `name` appears as a Name load (bare or as the attribute suffix
    of a `self.X` / `cls.X`) inside any in-scope function body."""
    funcs = [fn for class_name, fn in _collect_funcs(tree)
             if (class_name, fn.name) in IN_SCOPE]

    class V(ast.NodeVisitor):
        def __init__(self):
            self.hit = False
        def visit_Name(self, node):
            if isinstance(node.ctx, ast.Load) and node.id == name:
                self.hit = True
        def visit_Attribute(self, node):
            if isinstance(node.ctx, ast.Load) and node.attr == name:
                self.hit = True
            self.generic_visit(node)

    for fn in funcs:
        v = V()
        for stmt in fn.body:
            v.visit(stmt)
        if v.hit:
            return True
    return False


if __name__ == "__main__":
    sys.exit(main())
