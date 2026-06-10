"""StrictDoc project configuration.

Required at the project root for `strictdoc server .` to start: it resolves the
shared `@grammar` import used by every .sdoc file and tells StrictDoc which
documents and source paths to index. Without this file the server fails to load
the requirements documents.

When the architecture:design skill bootstraps a project it copies this file to
the project root and fills in the two project-specific values marked below.
"""
from strictdoc.core.project_config import ProjectConfig


def create_config() -> ProjectConfig:
    return ProjectConfig(
        # PROJECT-SPECIFIC: set to "<System Name> Architecture".
        project_title="Tic-Tac-Toe Architecture",
        project_features=[
            # Stable features.
            "TABLE_SCREEN",
            "TRACEABILITY_SCREEN",
            "DEEP_TRACEABILITY_SCREEN",
            "SEARCH",
            "TRACEABILITY_MATRIX_SCREEN",
            "REQUIREMENT_TO_SOURCE_TRACEABILITY",
            # "MATHJAX"

            # Experimental features.
            # "PROJECT_STATISTICS_SCREEN",
            # "TREE_MAP_SCREEN",
            # "REQIF",
            # "HTML2PDF",
            # "DIFF",
        ],
        include_doc_paths=[
            "/architecture/requirements/",
        ],
        grammars={
            "@grammar": "architecture/requirements/grammar.sgra",
        },
        source_root_path=".",
        # PROJECT-SPECIFIC: globs for the implementation source so StrictDoc can
        # link requirements to code. Adjust to the project's layout.
        include_source_paths=[
            "src/**",
        ],
    )
