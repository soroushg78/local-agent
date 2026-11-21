"""Shared AST helper utilities for tree-sitter node traversal."""

from __future__ import annotations

import hashlib
import tree_sitter


def compute_content_hash(source_code: str) -> str:
    """Computes SHA-256 digest of source code."""
    return hashlib.sha256(source_code.encode("utf-8")).hexdigest()


def get_preceding_docblock(node: tree_sitter.Node, code: bytes) -> str:
    """Collects contiguous comment nodes immediately preceding this AST node."""
    comments: list[str] = []
    curr: tree_sitter.Node | None = node.prev_sibling
    while curr is not None:
        if curr.type == "comment":
            comments.append(code[curr.start_byte:curr.end_byte].decode("utf-8").strip())
            curr = curr.prev_sibling
        elif curr.is_named:
            break
        else:
            curr = curr.prev_sibling
    comments.reverse()
    return "\n".join(comments)


def find_first_syntax_error(node: tree_sitter.Node) -> tuple[int, int, str] | None:
    """Finds the first ERROR or missing node in AST, returning (line, column, error_type)."""
    if node.is_error or node.type == "ERROR" or node.is_missing:
        return (node.start_point.row + 1, node.start_point.column + 1, node.type)
    for child in node.children:
        if child.has_error:
            err = find_first_syntax_error(child)
            if err is not None:
                return err
    return None
