"""Go AST contract and import extraction logic."""

from __future__ import annotations

import tree_sitter
from src.adapters.parser.ast_utils import compute_content_hash, get_preceding_docblock
from src.domain.entities.code_contract import FileContract, MethodSignature, TypeDefinition


def extract_go_imports(tree: tree_sitter.Tree, code: bytes) -> list[str]:
    """Extracts package import paths from Go AST."""
    imports: list[str] = []
    for child in tree.root_node.children:
        if child.type == "import_declaration":
            for spec in child.named_children:
                if spec.type == "import_spec_list":
                    for s in spec.named_children:
                        if s.type == "import_spec":
                            p = s.child_by_field_name("path")
                            if p:
                                imports.append(
                                    code[p.start_byte:p.end_byte].decode("utf-8").strip('"')
                                )
                elif spec.type == "import_spec":
                    p = spec.child_by_field_name("path")
                    if p:
                        imports.append(code[p.start_byte:p.end_byte].decode("utf-8").strip('"'))
    return imports


def extract_go_contract(file_path: str, source_code: str, tree: tree_sitter.Tree) -> FileContract:
    """Extracts Black-Box FileContract from Go AST."""
    code = source_code.encode("utf-8")
    content_hash = compute_content_hash(source_code)
    root = tree.root_node

    file_docblock = ""
    types: list[TypeDefinition] = []
    functions: list[MethodSignature] = []

    for child in root.children:
        if child.type == "package_clause":
            file_docblock = get_preceding_docblock(child, code)
        elif child.type == "type_declaration":
            doc = get_preceding_docblock(child, code)
            for spec in child.named_children:
                if spec.type == "type_spec":
                    name_node = spec.child_by_field_name("name")
                    type_node = spec.child_by_field_name("type")
                    if not name_node or not type_node:
                        continue
                    tname = code[name_node.start_byte:name_node.end_byte].decode("utf-8")
                    tp_node = spec.child_by_field_name("type_parameters")
                    if tp_node:
                        tname += code[tp_node.start_byte:tp_node.end_byte].decode("utf-8")
                    tkind = type_node.type
                    fields: list[str] = []
                    if tkind == "struct_type":
                        flist = type_node.child_by_field_name("fields")
                        if not flist and type_node.named_children:
                            flist = type_node.named_children[0]
                        if flist and flist.type == "field_declaration_list":
                            for f in flist.named_children:
                                if f.type == "field_declaration":
                                    fields.append(
                                        code[f.start_byte:f.end_byte].decode("utf-8").strip()
                                    )
                        types.append(
                            TypeDefinition(
                                kind="struct", name=tname, docblock=doc, fields=tuple(fields)
                            )
                        )
                    elif tkind == "interface_type":
                        for elem in type_node.named_children:
                            if elem.type in ("method_elem", "type_elem"):
                                fields.append(
                                    code[elem.start_byte:elem.end_byte].decode("utf-8").strip()
                                )
                        types.append(
                            TypeDefinition(
                                kind="interface", name=tname, docblock=doc, fields=tuple(fields)
                            )
                        )
        elif child.type in ("function_declaration", "method_declaration"):
            name_node = child.child_by_field_name("name")
            body_node = child.child_by_field_name("body")
            if not name_node or not body_node:
                continue
            fname = code[name_node.start_byte:name_node.end_byte].decode("utf-8")
            if not fname or not fname[0].isupper():
                continue
            doc = get_preceding_docblock(child, code)
            sig = code[child.start_byte:body_node.start_byte].decode("utf-8").strip()
            functions.append(
                MethodSignature(name=fname, signature=sig, docblock=doc, visibility="public")
            )

    return FileContract(
        file_path=file_path,
        language="go",
        content_hash=content_hash,
        file_docblock=file_docblock,
        imports=tuple(extract_go_imports(tree, code)),
        types=tuple(types),
        functions=tuple(functions),
    )
