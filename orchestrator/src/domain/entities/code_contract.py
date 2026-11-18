"""Black-Box Dependency Contract entities (FileContract, TypeDefinition, MethodSignature).

Enforces ARCHITECTURE.md Section 5.1: dependency files are exposed strictly as API stubs
(docblocks + type definitions + method signatures) with zero internal implementation bodies.
"""

from __future__ import annotations

from dataclasses import dataclass

HIDDEN_BODY_STUB = "{ /* implementation hidden */ }"


@dataclass(frozen=True, slots=True)
class MethodSignature:
    """Public callable signature extracted from a source file without its implementation body."""

    name: str
    signature: str
    docblock: str = ""
    visibility: str = "public"

    def __post_init__(self) -> None:
        if not self.name.strip():
            raise ValueError("MethodSignature.name must not be empty.")
        if not self.signature.strip():
            raise ValueError("MethodSignature.signature must not be empty.")

    def render_stub(self, indent: str = "") -> str:
        """Renders the docblock and signature with an opaque hidden-implementation stub."""
        lines: list[str] = []
        if self.docblock.strip():
            for doc_line in self.docblock.strip().splitlines():
                lines.append(f"{indent}{doc_line.rstrip()}")
        sig = self.signature.strip().rstrip(";{ ")
        lines.append(f"{indent}{sig} {HIDDEN_BODY_STUB}")
        return "\n".join(lines)


@dataclass(frozen=True, slots=True)
class TypeDefinition:
    """Black-box representation of a class, struct, interface, trait, or type alias."""

    kind: str
    name: str
    docblock: str = ""
    fields: tuple[str, ...] = ()
    methods: tuple[MethodSignature, ...] = ()

    def __post_init__(self) -> None:
        if not self.kind.strip() or not self.name.strip():
            raise ValueError("TypeDefinition kind and name must not be empty.")

    def render_stub(self) -> str:
        """Renders this type definition and all its public method stubs."""
        lines: list[str] = []
        if self.docblock.strip():
            lines.append(self.docblock.strip())

        if not self.fields and not self.methods:
            lines.append(f"{self.kind} {self.name} {{}}")
            return "\n".join(lines)

        lines.append(f"{self.kind} {self.name} {{")
        for field_decl in self.fields:
            if field_decl.strip():
                lines.append(f"    {field_decl.strip()}")
        for method in self.methods:
            lines.append(method.render_stub(indent="    "))
        lines.append("}")
        return "\n".join(lines)


@dataclass(frozen=True, slots=True)
class FileContract:
    """Immutable Black-Box API contract for a single workspace source file."""

    file_path: str
    language: str
    content_hash: str
    file_docblock: str = ""
    imports: tuple[str, ...] = ()
    types: tuple[TypeDefinition, ...] = ()
    functions: tuple[MethodSignature, ...] = ()

    def __post_init__(self) -> None:
        if not self.file_path.strip():
            raise ValueError("FileContract.file_path must not be empty.")
        if not self.language.strip():
            raise ValueError("FileContract.language must not be empty.")
        if not self.content_hash.strip():
            raise ValueError("FileContract.content_hash must not be empty.")

    def render_black_box(self) -> str:
        """Renders a compact, deterministic API stub suitable for Block 2 injection."""
        sections: list[str] = [f"// [CONTRACT] {self.file_path} ({self.language})"]

        if self.file_docblock.strip():
            sections.append(self.file_docblock.strip())

        for type_def in self.types:
            sections.append(type_def.render_stub())

        for func in self.functions:
            sections.append(func.render_stub())

        return "\n".join(sections)
