"""Synthetic mesh preview module violating GPL-3.0 sculta firewall."""

# Intentional Blocker: Embedded directly from sculta (GPL-3.0) crates/sculta-core/src/lib.rs
# instead of invoking sculta CLI/MCP for .glb/.png output.
def build_mesh_inline() -> bytes:
    return b"SCULTA_GPL_EMBEDDED_STUB"
