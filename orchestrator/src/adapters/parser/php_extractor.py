"""PHP AST contract and import extraction logic."""

from __future__ import annotations

import tree_sitter
from src.adapters.parser.ast_utils import compute_content_hash, get_preceding_docblock
from src.domain.entities.code_contract import FileContract, MethodSignature, TypeDefinition


def extract_php_imports(tree: tree_sitter.Tree, code: bytes) -> list[str]:
    """Extracts namespace use paths from PHP AST."""
    imports: list[str] = []
    for child in tree.root_node.children:
        if child.type == "namespace_use_declaration":
            prefix = ""
            for sub in child.named_children:
                if sub.type == "namespace_name":
                    prefix = code[sub.start_byte:sub.end_byte].decode("utf-8")
                elif sub.type == "namespace_use_group":
                    for clause in sub.named_children:
                        if clause.type == "namespace_use_clause":
                            cname_node = clause.child_by_field_name("name")
                            if not cname_node and clause.named_children:
                                cname_node = clause.named_children[0]
                            if cname_node:
                                cname = code[cname_node.start_byte:cname_node.end_byte].decode(
                                    "utf-8"
                                )
                                imports.append(f"{prefix}\\{cname}" if prefix else cname)
                elif sub.type == "namespace_use_clause":
                    qname = sub.child_by_field_name("name")
                    if not qname and sub.named_children:
                        qname = sub.named_children[0]
                    if qname:
                        t = code[qname.start_byte:qname.end_byte].decode("utf-8")
                        if t.startswith("function ") or t.startswith("const "):
                            t = t.split(" ", 1)[1]
                        imports.append(t)
    return imports


def extract_php_contract(file_path: str, source_code: str, tree: tree_sitter.Tree) -> FileContract:
    """Extracts Black-Box FileContract from PHP AST."""
    code = source_code.encode("utf-8")
    content_hash = compute_content_hash(source_code)
    root = tree.root_node

    file_docblock = ""
    types: list[TypeDefinition] = []
    functions: list[MethodSignature] = []

    for child in root.children:
        if child.type == "namespace_definition":
            file_docblock = get_preceding_docblock(child, code)
        elif child.type in ("class_declaration", "interface_declaration", "trait_declaration"):
            doc = get_preceding_docblock(child, code)
            name_node = child.child_by_field_name("name")
            if not name_node:
                continue
            cname = code[name_node.start_byte:name_node.end_byte].decode("utf-8")
            kind = child.type.replace("_declaration", "")
            fields: list[str] = []
            methods: list[MethodSignature] = []
            body = child.child_by_field_name("body")
            if body:
                for elem in body.named_children:
                    if elem.type in ("property_declaration", "const_declaration"):
                        text = code[elem.start_byte:elem.end_byte].decode("utf-8").strip()
                        if "private " not in text:
                            fields.append(text)
                    elif elem.type == "method_declaration":
                        m_name_node = elem.child_by_field_name("name")
                        m_body = elem.child_by_field_name("body")
                        if not m_name_node:
                            continue
                        m_name = code[m_name_node.start_byte:m_name_node.end_byte].decode("utf-8")
                        vis = "public"
                        for mod in elem.children:
                            if mod.type == "visibility_modifier":
                                vis = code[mod.start_byte:mod.end_byte].decode("utf-8").strip()
                        if vis == "private":
                            continue
                        m_doc = get_preceding_docblock(elem, code)
                        if m_body:
                            sig = code[elem.start_byte:m_body.start_byte].decode("utf-8").strip()
                            methods.append(
                                MethodSignature(
                                    name=m_name, signature=sig, docblock=m_doc, visibility=vis
                                )
                            )
                        else:
                            sig = code[elem.start_byte:elem.end_byte].decode("utf-8").strip()
                            fields.append(sig)
            types.append(
                TypeDefinition(
                    kind=kind,
                    name=cname,
                    docblock=doc,
                    fields=tuple(fields),
                    methods=tuple(methods),
                )
            )
        elif child.type == "function_definition":
            name_node = child.child_by_field_name("name")
            body_node = child.child_by_field_name("body")
            if name_node and body_node:
                fname = code[name_node.start_byte:name_node.end_byte].decode("utf-8")
                fdoc = get_preceding_docblock(child, code)
                sig = code[child.start_byte:body_node.start_byte].decode("utf-8").strip()
                functions.append(
                    MethodSignature(name=fname, signature=sig, docblock=fdoc, visibility="public")
                )

    return FileContract(
        file_path=file_path,
        language="php",
        content_hash=content_hash,
        file_docblock=file_docblock,
        imports=tuple(extract_php_imports(tree, code)),
        types=tuple(types),
        functions=tuple(functions),
    )
