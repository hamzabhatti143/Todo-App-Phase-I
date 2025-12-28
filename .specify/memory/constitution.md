<!--
Sync Impact Report:
- Version: 1.0.0 (initial constitution)
- Ratification Date: 2025-12-27
- Modified Principles: N/A (initial creation)
- Added Sections:
  * Core Principles (6 principles defined)
  * Project Structure Standards
  * Development Process Requirements
  * Governance
- Removed Sections: N/A (initial creation)
- Templates Requiring Updates:
  * ✅ .specify/templates/plan-template.md (reviewed - compatible)
  * ✅ .specify/templates/spec-template.md (reviewed - compatible)
  * ✅ .specify/templates/tasks-template.md (reviewed - compatible)
- Follow-up TODOs: None
-->

# Todo CLI Constitution

## Core Principles

### I. Code Quality Standards

All code MUST adhere to the following non-negotiable quality standards:

- **Python 3.13+** with complete type hints on all functions, methods, and class attributes
- **Clean code principles** (SOLID, DRY) strictly enforced - no code duplication permitted
- **Maximum function length**: 20 lines (excluding docstrings and comments)
- **Dataclasses** MUST be used for all data models (no dictionaries for structured data)
- **Comprehensive error handling**: All user inputs validated, clear error messages, no unhandled exceptions

**Rationale**: These standards ensure code maintainability, readability, and reliability. Type hints catch errors early. Short functions improve testability. Dataclasses provide type safety and reduce boilerplate.

### II. Project Structure Mandate

The project structure is standardized and MUST be followed exactly:

- **UV package manager**: Mandatory for all Python operations (no pip, venv, or poetry)
- **Source location**: All source code under `src/` directory at repository root
- **Module organization**:
  - `src/models/` - Data models (dataclasses only)
  - `src/services/` - Business logic and state management
  - `src/cli/` - Command-line interface handlers
  - `src/utils/` - Shared utilities and helpers
- **Import convention**: All imports relative to `src/` (use absolute imports from src root)

**Rationale**: Consistent structure reduces cognitive load. UV provides fast, reliable dependency management. Clear separation of concerns (models/services/cli) supports maintainability and testing.

### III. Spec-Driven Development (NON-NEGOTIABLE)

All development MUST follow the spec-driven workflow - no manual coding allowed:

1. **Specification first**: Run `/sp.specify` with feature description
2. **Planning phase**: Run `/sp.plan` to create implementation plan
3. **Task breakdown**: Run `/sp.tasks` to generate actionable tasks
4. **Agent-based implementation**: Use `@python-cli-dev` agent for all code implementation
5. **Review gate**: Use `@code-reviewer` before any commits
6. **Documentation gate**: Use `@documentation-writer` after feature completion

**Rationale**: Spec-driven development ensures alignment between requirements and implementation. Prevents scope creep, missed requirements, and improper architecture decisions. Agent-based workflow ensures consistency and adherence to standards.

### IV. Testing Requirements

Manual testing MUST be performed for all features:

- **Coverage**: All 5 basic features (Add, View, Update, Delete, Complete) tested
- **Test scenarios**: Both success cases and error cases validated
- **Validation agent**: Use `@testing-expert` for test validation and guidance
- **Manual execution**: Test each command with valid and invalid inputs
- **Session persistence**: Verify in-memory state maintains correctly during application lifetime

**Rationale**: In-memory CLI applications require thorough manual testing since state only persists during runtime. Automated tests not required for this hackathon scope, but manual validation ensures quality.

### V. Documentation Standards

Comprehensive documentation MUST be maintained:

- **README.md**: Setup instructions, usage examples, project structure overview
- **CLAUDE.md**: Development workflow, agent usage, code standards reference
- **Inline docstrings**: All modules, classes, and public functions documented
- **specs/ folder**: All specifications, plans, and tasks preserved for traceability
- **Code comments**: Logic explanations where non-obvious (but prefer self-documenting code)

**Rationale**: Documentation enables onboarding, maintenance, and knowledge transfer. Spec artifacts provide full development history. Inline docs support IDE tooling and developer understanding.

### VI. Feature Requirements (5 Basic Features)

The application MUST implement exactly these five features (no more, no less):

1. **Add**: Add todo with title and description via command-line arguments
2. **View**: List all todos with status indicators (complete/incomplete) and IDs
3. **Update**: Update existing todo by ID with new title and/or description
4. **Delete**: Delete todo by ID with confirmation
5. **Complete**: Toggle todo completion status by ID

**Rationale**: Clear feature scope prevents feature creep and ensures focused implementation. These five features provide complete CRUD operations for a minimal viable todo application.

## Project Structure Standards

### Repository Layout

```
todo-hackathon/
├── .claude/                    # Claude Code configuration
│   ├── commands/               # Custom slash commands
│   ├── skills/                 # Auto-invoked skills
│   └── subagents/              # Subagent configurations
├── .specify/                   # Spec-Kit Plus framework
│   ├── memory/                 # Constitution and project memory
│   ├── templates/              # Spec, plan, tasks templates
│   └── scripts/                # Automation scripts
├── specs/                      # Feature specifications
│   └── [feature-name]/         # Per-feature directories
│       ├── spec.md             # Feature specification
│       ├── plan.md             # Implementation plan
│       └── tasks.md            # Task breakdown
├── src/                        # Application source code
│   ├── models/                 # Data models (dataclasses)
│   ├── services/               # Business logic
│   ├── cli/                    # CLI command handlers
│   ├── utils/                  # Shared utilities
│   └── main.py                 # Application entry point
├── history/                    # Development history
│   ├── prompts/                # Prompt History Records
│   └── adr/                    # Architecture Decision Records
├── CLAUDE.md                   # Claude Code instructions
├── README.md                   # Project documentation
└── pyproject.toml              # UV project configuration
```

### File Naming Conventions

- Python modules: `snake_case.py`
- Classes: `PascalCase`
- Functions/methods: `snake_case`
- Constants: `UPPER_SNAKE_CASE`
- Spec files: `spec.md`, `plan.md`, `tasks.md`

## Development Process Requirements

### Workflow Enforcement

Every feature MUST follow this exact sequence:

1. **Specify** (`/sp.specify <description>`):
   - User describes feature in natural language
   - System generates structured specification in `specs/[feature]/spec.md`
   - User reviews and approves specification

2. **Plan** (`/sp.plan`):
   - System generates implementation plan in `specs/[feature]/plan.md`
   - Architecture decisions documented
   - Technical approach defined
   - User reviews and approves plan

3. **Tasks** (`/sp.tasks`):
   - System generates task breakdown in `specs/[feature]/tasks.md`
   - Tasks ordered by dependencies
   - Parallel tasks identified
   - User reviews and approves tasks

4. **Implement** (via `@python-cli-dev` agent):
   - Agent executes tasks from `tasks.md`
   - Code written following all constitution principles
   - Progress tracked and reported

5. **Review** (via `@code-reviewer` subagent):
   - Code quality verification
   - Spec compliance check
   - Best practices validation
   - Issues identified and fixed

6. **Document** (via `@documentation-writer` subagent):
   - README.md updated
   - Inline documentation verified
   - Usage examples added

7. **Commit** (automated via git workflow):
   - Changes committed with descriptive messages
   - Spec artifacts included in commits

### Agent Responsibilities

- **@python-cli-dev**: Primary implementation agent - writes all application code
- **@testing-expert**: Testing guidance and validation
- **@code-reviewer**: Pre-commit code quality review
- **@documentation-writer**: Post-feature documentation updates
- **@refactoring-expert**: Code quality improvements without functionality changes

### Quality Gates

Before any commit:
1. ✅ All code follows principles I-VI
2. ✅ `@code-reviewer` approval obtained
3. ✅ Manual testing completed
4. ✅ Documentation updated
5. ✅ No unresolved TODO comments in code

### Prohibited Practices

- ❌ Manual coding outside agent workflow
- ❌ Committing without `@code-reviewer` approval
- ❌ Functions exceeding 20 lines
- ❌ Missing type hints
- ❌ Code duplication
- ❌ Dictionary-based data models (use dataclasses)
- ❌ Direct python execution (must use `uv run`)
- ❌ Skipping specification/planning phases
- ❌ Adding features beyond the defined 5 basic features

## Governance

### Constitutional Authority

This constitution supersedes all other development practices and guidelines. When conflicts arise between this constitution and other documentation or conventions, this constitution takes precedence.

### Amendment Procedure

Amendments to this constitution require:
1. Documented justification for the change
2. Impact analysis on existing code and workflows
3. Migration plan for affected components
4. Approval before implementation
5. Version increment following semantic versioning

### Compliance Verification

All pull requests and code reviews MUST verify compliance with this constitution. Non-compliant code MUST NOT be merged.

### Complexity Justification

Any deviation from constitutional principles MUST be justified in writing with:
- Specific reason the deviation is necessary
- Simpler alternatives considered and why they were rejected
- Approval from project stakeholders

### Runtime Development Guidance

For agent-specific development guidance, refer to `CLAUDE.md` in the repository root. That file contains operational instructions for Claude Code agents and complements this constitution.

**Version**: 1.0.0 | **Ratified**: 2025-12-27 | **Last Amended**: 2025-12-27
