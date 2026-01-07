---
id: 1
title: Create Evolution of Todo Constitution
stage: constitution
date: 2026-01-07
surface: agent
model: claude-sonnet-4-5-20250929
feature: none
branch: master
user: human
command: /sp.constitution
labels: ["project-governance", "spec-driven-development", "phase-architecture"]
links:
  spec: null
  ticket: null
  adr: null
  pr: null
files:
  - .specify/memory/constitution.md
tests:
  - null
---

## Prompt

Create a single global constitution for the entire "Evolution of Todo" project covering Phase I through Phase V.

This constitution must define:

1. Spec-Driven Development as mandatory
   - No agent may write code without approved specs and tasks
   - All work must follow: Constitution → Specs → Plan → Tasks → Implement

2. Agent Behavior Rules
   - No manual coding by humans
   - No feature invention
   - No deviation from approved specifications
   - Refinement must occur at spec level, not code level

3. Phase Governance
   - Each phase is strictly scoped by its specification
   - Future-phase features must never leak into earlier phases
   - Architecture may evolve only through updated specs and plans

4. Technology Constraints for Phase I
   - Python 3.13+ only
   - UV for package management
   - Standard library only (no external packages)
   - In-memory storage only
   - Console interface only

5. Quality Principles
   - Clean code
   - Type hints required
   - Docstrings required (Google style)
   - Test-first approach mandatory
   - Edge case testing required

## Response snapshot

Created a comprehensive global constitution (v1.0.0) for the "Evolution of Todo" project covering Phases I–V. The constitution includes:

**6 Core Principles:**
1. **Spec-Driven Development (SDD)** – Mandatory workflow: Constitution → Spec → Plan → Tasks → Code
2. **No Manual Coding by Humans** – Clear separation of roles; humans define requirements, agents execute them
3. **No Feature Invention** – Agents implement exactly what specs state, nothing more or less
4. **Phase Governance** – Five phases with strict scoping; future features never leak into earlier phases
5. **Technology Constraints (Phase I)** – Python 3.13+, UV, standard library only, in-memory, console interface
6. **Quality Principles** – Type hints, Google-style docstrings, PEP 8, test-first, 100% scenario coverage

**Development Workflow:**
- Defined agent execution flow with six gates (spec approval → architecture → tasks → implementation → review → integration)
- Specified refinement procedures for specs, architecture, and code review feedback
- Established testing gates (unit, integration, acceptance, manual)

**Governance:**
- Constitution authority with compliance checks for all artifacts
- Amendment procedure requiring rationale, impact analysis, and version bumping
- Semantic versioning rules (MAJOR/MINOR/PATCH)
- Post-phase compliance reviews

**Validation:**
- No unexplained placeholder tokens remain
- All principles are declarative and testable
- Dates in ISO format (YYYY-MM-DD)
- File written to `.specify/memory/constitution.md`

## Outcome

- ✅ Impact: Global project governance established; no manual agent deviation possible; clear phase boundaries prevent architectural bleed
- 🧪 Tests: Constitution structure validated; all principles testable against specifications and code reviews
- 📁 Files: `.specify/memory/constitution.md` (1.0.0)
- 🔁 Next prompts: `/sp.specify` for Phase I feature specifications; `/sp.plan` for architecture validation; Phase I implementation follows
- 🧠 Reflection: SDD discipline is now explicitly required; any future feature work must trace back to approved spec; human role clearly separated from agent execution

## Evaluation notes (flywheel)

- Failure modes observed: None—constitution is self-contained and requires no external dependencies
- Graders run and results: Not applicable (governance document)
- Prompt variant: None
- Next experiment: Validate constitution compliance in next spec/plan/tasks cycle
