"""TypeScript and TSX AST contract and import extraction logic."""

from __future__ import annotations

import tree_sitter
from src.adapters.parser.ast_utils import compute_content_hash, get_preceding_docblock
from src.domain.entities.code_contract import FileContract, MethodSignature, TypeDefinition


def extract_ts_imports(tree: tree_sitter.Tree, code: bytes) -> list[str]:
    """Extracts module import sources from TS/TSX AST."""
    imports: list[str] = []
    for child in tree.root_node.children:
        if child.type in ("import_statement", "export_statement"):
            src_node = child.child_by_field_name("source")
            if src_node:
                val = code[src_node.start_byte:src_node.end_byte].decode("utf-8").strip("'\"")
                imports.append(val)
    return imports


def extract_ts_contract(
    file_path: str,
    source_code: str,
    tree: tree_sitter.Tree,
    is_tsx: bool = False,
) -> FileContract:
    """Extracts Black-Box FileContract from TypeScript / TSX AST."""
    code = source_code.encode("utf-8")
    content_hash = compute_content_hash(source_code)
    root = tree.root_node

    types: list[TypeDefinition] = []
    functions: list[MethodSignature] = []

    def _add_class(node: tree_sitter.Node, doc: str) -> None:
        name_node = node.child_by_field_name("name")
        if not name_node:
            return
        cname = code[name_node.start_byte:name_node.end_byte].decode("utf-8")
        fields: list[str] = []
        methods: list[MethodSignature] = []
        body = node.child_by_field_name("body")
        if body:
            for elem in body.named_children:
                if elem.type in ("public_field_definition", "field_definition", "property_definition"):
                    text = code[elem.start_byte:elem.end_byte].decode("utf-8").strip()
                    is_private = any(
                        m.type == "accessibility_modifier"
                        and code[m.start_byte:m.end_byte] == b"private"
                        for m in elem.children
                    )
                    if not is_private and not text.startswith("#"):
                        fields.append(text)
                elif elem.type == "method_definition":
                    m_name_node = elem.child_by_field_name("name")
                    m_body = elem.child_by_field_name("body")
                    if not m_name_node or not m_body:
                        continue
                    m_name = code[m_name_node.start_byte:m_name_node.end_byte].decode("utf-8")
                    if m_name.startswith("#") or any(
                        m.type == "accessibility_modifier"
                        and code[m.start_byte:m.end_byte] == b"private"
                        for m in elem.children
                    ):
                        continue
                    m_doc = get_preceding_docblock(elem, code)
                    sig = code[elem.start_byte:m_body.start_byte].decode("utf-8").strip()
                    methods.append(
                        MethodSignature(name=m_name, signature=sig, docblock=m_doc, visibility="public")
                    )
        types.append(
            TypeDefinition(kind="class", name=cname, docblock=doc, fields=tuple(fields), methods=tuple(methods))
        )

    def _add_interface(node: tree_sitter.Node, doc: str) -> None:
        name_node = node.child_by_field_name("name")
        if not name_node:
            return
        iname = code[name_node.start_byte:name_node.end_byte].decode("utf-8")
        fields: list[str] = []
        body = node.child_by_field_name("body")
        if body:
            for elem in body.named_children:
                fields.append(code[elem.start_byte:elem.end_byte].decode("utf-8").strip())
        types.append(TypeDefinition(kind="interface", name=iname, docblock=doc, fields=tuple(fields)))

    def _add_function(node: tree_sitter.Node, doc: str) -> None:
        name_node = node.child_by_field_name("name")
        body_node = node.child_by_field_name("body")
        if not name_node or not body_node:
            return
        fname = code[name_node.start_byte:name_node.end_byte].decode("utf-8")
        sig = code[node.start_byte:body_node.start_byte].decode("utf-8").strip()
        functions.append(MethodSignature(name=fname, signature=sig, docblock=doc, visibility="public"))

    def _add_enum(node: tree_sitter.Node, doc: str) -> None:
        name_node = node.child_by_field_name("name")
        if not name_node:
            return
        ename = code[name_node.start_byte:name_node.end_byte].decode("utf-8")
        fields: list[str] = []
        body = node.child_by_field_name("body")
        if body:
            for elem in body.named_children:
                fields.append(code[elem.start_byte:elem.end_byte].decode("utf-8").strip())
        types.append(TypeDefinition(kind="enum", name=ename, docblock=doc, fields=tuple(fields)))

    def _add_lexical(node: tree_sitter.Node, doc: str) -> None:
        for decl in node.named_children:
            if decl.type == "variable_declarator":
                name_node = decl.child_by_field_name("name")
                val_node = decl.child_by_field_name("value")
                if not name_node or not val_node or val_node.type != "arrow_function":
                    continue
                body = val_node.child_by_field_name("body")
                if not body:
                    continue
                fname = code[name_node.start_byte:name_node.end_byte].decode("utf-8")
                sig = f"const {code[decl.start_byte:body.start_byte].decode('utf-8').strip()}"
                functions.append(
                    MethodSignature(name=fname, signature=sig, docblock=doc, visibility="public")
                )

    file_docblock = ""
    first_named = root.named_children[0] if root.named_children else None
    if first_named and first_named.type in ("import_statement", "export_statement"):
        file_docblock = get_preceding_docblock(first_named, code)

    for child in root.children:
        if child.type == "export_statement":
            doc = get_preceding_docblock(child, code)
            for sub in child.named_children:
                if sub.type == "class_declaration":
                    _add_class(sub, doc)
                elif sub.type == "interface_declaration":
                    _add_interface(sub, doc)
                elif sub.type == "enum_declaration":
                    _add_enum(sub, doc)
                elif sub.type == "type_alias_declaration":
                    tname_node = sub.child_by_field_name("name")
                    if tname_node:
                        tname = code[tname_node.start_byte:tname_node.end_byte].decode("utf-8")
                        types.append(
                            TypeDefinition(
                                kind="type",
                                name=tname,
                                docblock=doc,
                                fields=(code[sub.start_byte:sub.end_byte].decode("utf-8").strip(),),
                            )
                        )
                elif sub.type == "function_declaration":
                    _add_function(sub, doc)
                elif sub.type == "lexical_declaration":
                    _add_lexical(sub, doc)
        elif child.type == "class_declaration":
            _add_class(child, get_preceding_docblock(child, code))
        elif child.type == "interface_declaration":
            _add_interface(child, get_preceding_docblock(child, code))
        elif child.type == "enum_declaration":
            _add_enum(child, get_preceding_docblock(child, code))
        elif child.type == "function_declaration":
            _add_function(child, get_preceding_docblock(child, code))

    lang_tag = "tsx" if is_tsx else "typescript"
    return FileContract(
        file_path=file_path,
        language=lang_tag,
        content_hash=content_hash,
        file_docblock=file_docblock,
        imports=tuple(extract_ts_imports(tree, code)),
        types=tuple(types),
        functions=tuple(functions),
    )
