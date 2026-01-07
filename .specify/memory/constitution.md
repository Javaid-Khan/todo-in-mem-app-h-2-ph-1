<!-- Sync Impact Report
  Version: 1.0.0 (initial creation from template)
  Stage: constitution
  Added Sections:
    - Core Principles (6 principles)
    - Phase Governance (Phases I-V structure)
    - Technology Constraints (Phase I specific)
    - Quality Principles (code standards + testing)
    - Development Workflow & Governance
  Modified Principles: N/A (initial)
  Templates flagged for verification: plan-template.md, spec-template.md, tasks-template.md
-->

# Evolution of Todo Constitution

## Core Principles

### I. Spec-Driven Development (SDD) - Mandatory

Every feature starts with an approved specification. **No agent may write code without an approved spec and corresponding task list.** All work must follow this strict sequence:

1. Constitution (project-wide rules)
2. Feature Specification (requirements and user stories)
3. Implementation Plan (architectural design)
4. Task List (testable work items)
5. Implementation (code following approved tasks)

This discipline ensures alignment, traceability, and prevents feature drift. Specifications are living documents but changes require explicit amendment, not ad-hoc code changes.

**Rationale**: Spec-first development enables clear scope control, prevents rework, and ensures all stakeholders understand requirements before implementation begins.

### II. No Manual Coding by Humans

Humans define what to build; agents implement it. Human developers write specifications, approve plans, and review results. Agents execute approved work items precisely as specified without invention or deviation.

**Rules:**
- Humans MUST NOT directly edit code
- Humans MUST use `/sp.specify` to define features
- Humans MUST use `/sp.plan` to validate architecture
- Agents MUST NOT skip steps (spec → plan → tasks → code)
- Agents MUST NOT invent features beyond the specification
- Agents MUST flag out-of-scope work immediately

**Rationale**: This separation prevents scope creep, improves auditability, and ensures features are intentional and approved before implementation.

### III. No Feature Invention

Agents implement exactly what the specification states—nothing more, nothing less. Feature refinement happens at the specification level, never in code.

**Rules:**
- If a spec is ambiguous, agents ask clarifying questions; they do not assume
- If a spec is incomplete, agents document gaps in task descriptions
- Code changes must have corresponding task references
- Out-of-scope requests are documented and routed to specification amendment

**Rationale**: Prevents scope creep, maintains predictability, and keeps work items bounded and testable.

### IV. Phase Governance - Strict Scoping

The "Evolution of Todo" spans five phases, each with its own specification and constraints. **Future-phase features must never leak into earlier phases.** Each phase is self-contained until officially transitioned.

**Phase Structure:**
- **Phase I (Complete)**: In-memory console app, Python 3.13+, standard library only
- **Phase II**: Persistence layer (TBD by future spec)
- **Phase III**: Web interface (TBD by future spec)
- **Phase IV**: Multi-user & collaboration (TBD by future spec)
- **Phase V**: Advanced features (TBD by future spec)

**Rules:**
- Architecture may evolve only through updated specifications and plans
- Code must not contain conditional logic for future phases
- Database decisions in Phase II cannot influence Phase I implementation
- Technology choices are locked per phase until spec amendment
- Each phase gates on the previous phase's completion

**Rationale**: Prevents premature complexity, maintains clear scope boundaries, and enables independent delivery of each phase.

### V. Technology Constraints - Phase I

Phase I is a console-based in-memory application with strict technology choices to maximize simplicity and learning.

**Required:**
- **Language**: Python 3.13 or later
- **Package Management**: UV (uv) for dependency management
- **Dependencies**: Standard library only—no external packages
- **Storage**: In-memory only (no files, databases, or persistence)
- **Interface**: Console interface (stdin/stdout/stderr)
- **Testing**: unittest or built-in test framework only

**Rationale**: Constraints force clarity, eliminate unnecessary complexity, and ensure the core domain logic is well-understood before adding infrastructure.

### VI. Quality Principles - Non-Negotiable

Code delivered in any phase must meet these standards to be considered "done."

**Code Quality:**
- All code MUST include type hints (Python 3.13+ typing features)
- All public functions and classes MUST include docstrings (Google style)
- Code MUST follow PEP 8 style guidelines
- Code MUST be readable and self-documenting; comments explain "why," not "what"

**Testing:**
- Test-first approach: specs → tests → implementation
- All acceptance scenarios in the spec MUST have passing tests
- Edge cases from the spec MUST be tested
- Integration tests MUST verify multi-component interactions
- Test coverage MUST be visible and tracked

**Simplicity:**
- No over-engineering; implement only what the spec requires
- No speculative features or "future-proofing" code
- Code duplication is acceptable if it keeps code simple; abstractions require justification
- All complexity must be documented and justified in the specification

**Rationale**: These standards ensure maintainability, catch bugs early, and make code safe for handoff to future phases.

## Development Workflow

### Agent Execution Flow

1. **Spec Approval**: Human approves `/sp.specify` output
2. **Architecture Design**: Agent runs `/sp.plan`, human approves
3. **Task Generation**: Agent generates tasks via `/sp.tasks`, human reviews
4. **Implementation**: Agent implements each task, runs tests, confirms acceptance
5. **Review**: Human reviews PRs with reference to spec and task list
6. **Integration**: Agent handles merges and deployment per phase gates

### Refinement & Amendment

- **Spec Issues**: Document in spec as "NEEDS CLARIFICATION," ask human, update spec
- **Architecture Changes**: Propose via plan amendment with updated tradeoff analysis
- **Task Scope Drift**: Flag immediately; route to spec amendment if out-of-scope
- **Code Review Feedback**: Update spec/plan/task if feedback reveals unmet requirement; do not patch code in isolation

### Testing Gates

- **Unit Tests**: Must pass before code review
- **Integration Tests**: Must pass before merge
- **Acceptance Tests**: Must verify all scenarios from spec
- **Manual Acceptance**: Human confirms "Definition of Done" before phase completion

## Governance

### Constitution Authority

This constitution is the authoritative source for development practices and principles. All specifications, plans, tasks, and code reviews must verify alignment with these principles.

**Compliance Checks:**
- Specs MUST explicitly state how they comply with Principles I–VI
- Plans MUST include a "Constitution Check" section verifying no violations
- Tasks MUST reference the specification and plan they implement
- PRs MUST include a commit message referencing the task(s) they close

### Amendment Procedure

Constitution amendments require:

1. **Rationale**: Document the issue and proposed change
2. **Impact Analysis**: Identify affected principles, phases, and templates
3. **Human Approval**: Requires explicit consent from project lead
4. **Version Bump**: Increment version per semantic versioning
5. **Template Sync**: Update `.specify/templates/` to reflect new guidance
6. **Commit**: Create a dedicated commit with title `docs: amend constitution to vX.Y.Z`

**Versioning:**
- **MAJOR** (1.0.0 → 2.0.0): Backward-incompatible principle removal or redefinition
- **MINOR** (1.0.0 → 1.1.0): New principle, new phase, or materially expanded guidance
- **PATCH** (1.0.0 → 1.0.1): Clarifications, wording, non-semantic refinements

### Compliance Review

After each phase completion:

- Review all code against Quality Principles (code, tests, docs)
- Verify no future-phase features leaked into current phase
- Confirm all acceptance scenarios from spec have passing tests
- Update this constitution if new patterns or issues emerge

---

**Version**: 1.0.0 | **Ratified**: 2026-01-07 | **Last Amended**: 2026-01-07
