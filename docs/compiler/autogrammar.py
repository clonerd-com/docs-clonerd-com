"""
AutoGrammar specification and AST validator for Semcod view-logic DSL.
Enforces closed, deterministic grammar on extracted code logic.
"""
from __future__ import annotations

import hashlib
import json
import re
from dataclasses import asdict, dataclass, field
from typing import Any

SCHEMA_ID = "semcod.view-logic.dsl/v1"
URI_PATTERN = re.compile(r"^proc://[a-zA-Z0-9.-]+(/[a-zA-Z0-9_.-]+)+$")
URN_PATTERN = re.compile(r"^urn:[a-zA-Z0-9_-]+(:[a-zA-Z0-9_.-]+)+(#[a-zA-Z0-9_]+)?$")
VIEW_ID_PATTERN = re.compile(r"^[a-z0-9_]{2,32}$")


def canonical_json(data: Any) -> str:
    """Produces sorted, deterministic canonical JSON for content hashing."""
    return json.dumps(data, ensure_ascii=False, sort_keys=True, separators=(",", ":"))


def compute_dsl_digest(data: Any) -> str:
    """Calculates SHA-256 digest over canonical JSON representation."""
    return hashlib.sha256(canonical_json(data).encode("utf-8")).hexdigest()


@dataclass
class CQRSCommandAST:
    action: str
    uri: str
    urn: str
    desc: str
    form: str | None = None
    params: list[str] = field(default_factory=list)

    def validate(self) -> list[str]:
        errs = []
        if not self.action or not isinstance(self.action, str):
            errs.append(f"Invalid CQRS action: {self.action}")
        if not URI_PATTERN.match(self.uri):
            errs.append(f"Invalid CQRS process URI: {self.uri}")
        if not URN_PATTERN.match(self.urn):
            errs.append(f"Invalid CQRS code URN: {self.urn}")
        return errs


@dataclass
class APIEndpointAST:
    method: str
    path: str
    desc: str

    def validate(self) -> list[str]:
        errs = []
        if self.method.upper() not in {"GET", "POST", "PUT", "PATCH", "DELETE"}:
            errs.append(f"Invalid HTTP method: {self.method}")
        if not self.path.startswith("/"):
            errs.append(f"Invalid API path: {self.path}")
        return errs


@dataclass
class StateTransitionAST:
    from_state: str
    to_state: str
    event: str
    guard: str | None = None
    action: str | None = None


@dataclass
class UIActionAST:
    name: str
    trigger: str
    handler: str
    target: str | None = None


@dataclass
class SurfaceAST:
    id: str
    title: str
    description: str
    views: list[str] = field(default_factory=list)

    def validate(self) -> list[str]:
        errs = []
        if not self.id:
            errs.append(f"Surface missing ID: {self}")
        if not self.views:
            errs.append(f"Surface {self.id} has no registered views")
        return errs


@dataclass
class ViewAST:
    id: str
    label: str
    surface: str
    icon: str
    entity: str | None
    description: str
    route_pattern: str
    roles: list[str]
    cqrs_commands: list[CQRSCommandAST] = field(default_factory=list)
    api_endpoints: list[APIEndpointAST] = field(default_factory=list)
    lifecycle_states: list[str] = field(default_factory=list)
    transitions: list[StateTransitionAST] = field(default_factory=list)
    ui_actions: list[UIActionAST] = field(default_factory=list)
    sources: list[str] = field(default_factory=list)

    def validate(self) -> list[str]:
        errs = []
        if not VIEW_ID_PATTERN.match(self.id):
            errs.append(f"View ID violates grammar: {self.id}")
        if not self.label:
            errs.append(f"View {self.id} missing label")
        if not self.route_pattern:
            errs.append(f"View {self.id} missing route pattern")
        for cmd in self.cqrs_commands:
            errs.extend(cmd.validate())
        for ep in self.api_endpoints:
            errs.extend(ep.validate())
        return errs


@dataclass
class ViewLogicDSLDocument:
    schema: str
    generator: str
    sources_digest: str
    dsl_digest: str
    surfaces: dict[str, SurfaceAST]
    views: dict[str, ViewAST]

    def to_dict(self) -> dict[str, Any]:
        return {
            "schema": self.schema,
            "generator": self.generator,
            "sources_digest": self.sources_digest,
            "dsl_digest": self.dsl_digest,
            "surfaces": {k: asdict(v) for k, v in self.surfaces.items()},
            "views": {k: asdict(v) for k, v in self.views.items()},
        }


def validate_view_logic_dsl(data: dict[str, Any] | ViewLogicDSLDocument) -> list[str]:
    """Validates raw DSL document against AutoGrammar rules."""
    if isinstance(data, ViewLogicDSLDocument):
        data = data.to_dict()
    errors: list[str] = []
    if data.get("schema") != SCHEMA_ID:
        errors.append(f"Invalid schema: expected {SCHEMA_ID}, got {data.get('schema')}")

    surfaces = data.get("surfaces", {})
    if not isinstance(surfaces, dict) or not surfaces:
        errors.append("Document missing 'surfaces' map")
    else:
        for sid, sdata in surfaces.items():
            if not isinstance(sdata, dict):
                errors.append(f"Surface {sid} must be an object")
            elif "title" not in sdata or "views" not in sdata:
                errors.append(f"Surface {sid} missing required fields ('title', 'views')")

    views = data.get("views", {})
    if not isinstance(views, dict) or not views:
        errors.append("Document missing 'views' map")
    else:
        for vid, vdata in views.items():
            if not isinstance(vdata, dict):
                errors.append(f"View {vid} must be an object")
                continue
            if not VIEW_ID_PATTERN.match(vid):
                errors.append(f"View ID {vid} does not conform to pattern")
            if "route_pattern" not in vdata:
                errors.append(f"View {vid} missing 'route_pattern'")
            if "cqrs_commands" not in vdata or not isinstance(vdata["cqrs_commands"], list):
                errors.append(f"View {vid} missing 'cqrs_commands' list")
            else:
                for c in vdata["cqrs_commands"]:
                    if not URI_PATTERN.match(c.get("uri", "")):
                        errors.append(f"View {vid} command has invalid uri: {c.get('uri')}")
                    if not URN_PATTERN.match(c.get("urn", "")):
                        errors.append(f"View {vid} command has invalid urn: {c.get('urn')}")

    return errors
