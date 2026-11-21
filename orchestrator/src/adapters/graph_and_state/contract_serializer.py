"""Black-box code contract serialization and deserialization routines."""

from __future__ import annotations

import json
from typing import Any

from src.domain.entities.code_contract import (
    FileContract,
    MethodSignature,
    TypeDefinition,
)


def contract_to_dict(contract: FileContract) -> dict[str, Any]:
    """Converts a FileContract into a JSON-serializable dictionary."""
    return {
        "file_path": contract.file_path,
        "language": contract.language,
        "content_hash": contract.content_hash,
        "file_docblock": contract.file_docblock,
        "imports": list(contract.imports),
        "types": [
            {
                "kind": t.kind,
                "name": t.name,
                "docblock": t.docblock,
                "fields": list(t.fields),
                "methods": [
                    {
                        "name": m.name,
                        "signature": m.signature,
                        "docblock": m.docblock,
                        "visibility": m.visibility,
                    }
                    for m in t.methods
                ],
            }
            for t in contract.types
        ],
        "functions": [
            {
                "name": f.name,
                "signature": f.signature,
                "docblock": f.docblock,
                "visibility": f.visibility,
            }
            for f in contract.functions
        ],
    }


def dict_to_contract(data: dict[str, Any]) -> FileContract:
    """Reconstructs a FileContract entity from a dictionary."""
    types = tuple(
        TypeDefinition(
            kind=str(t["kind"]),
            name=str(t["name"]),
            docblock=str(t.get("docblock", "")),
            fields=tuple(str(fld) for fld in t.get("fields", ())),
            methods=tuple(
                MethodSignature(
                    name=str(m["name"]),
                    signature=str(m["signature"]),
                    docblock=str(m.get("docblock", "")),
                    visibility=str(m.get("visibility", "public")),
                )
                for m in t.get("methods", ())
            ),
        )
        for t in data.get("types", ())
    )
    functions = tuple(
        MethodSignature(
            name=str(f["name"]),
            signature=str(f["signature"]),
            docblock=str(f.get("docblock", "")),
            visibility=str(f.get("visibility", "public")),
        )
        for f in data.get("functions", ())
    )
    return FileContract(
        file_path=str(data["file_path"]),
        language=str(data["language"]),
        content_hash=str(data["content_hash"]),
        file_docblock=str(data.get("file_docblock", "")),
        imports=tuple(str(imp) for imp in data.get("imports", ())),
        types=types,
        functions=functions,
    )


def serialize_contract(contract: FileContract) -> str:
    """Serializes a FileContract into a compact JSON string."""
    return json.dumps(contract_to_dict(contract), ensure_ascii=False)


def deserialize_contract(json_str: str) -> FileContract:
    """Deserializes a JSON string into a FileContract entity."""
    data = json.loads(json_str)
    if not isinstance(data, dict):
        raise ValueError(f"Expected JSON object for FileContract, got {type(data)}")
    return dict_to_contract(data)
