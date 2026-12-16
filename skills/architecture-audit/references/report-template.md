# Architecture audit report template

Produce every section below, in this order, with these numbers. For `lang=fa`, translate the headings and keep the numbers. Replace guidance in _italics_ with content. A section that does not apply stays in the report with one sentence explaining why.

Diagrams are Mermaid, contain only relationships established in Pass 3, use solid edges (`-->`) for confirmed and dashed (`-.->`) for inferred, and stay readable (about 25 nodes at most; split if larger). Quote labels containing punctuation or non-ASCII text: `A["label"]`.

---

```markdown
# Backend Architecture Audit — <project name>

> Date: YYYY-MM-DD · Commit: <short sha or "not a git repository"> · Scope: <whole backend | path> · Plugin: source-code-engineering-audit / architecture-audit

## 1. Executive Summary
_One or two paragraphs a CTO can read alone: what the system is, how it is built, the overall architectural health, the few findings that matter most, what to do first._

## 2. Audit Scope and Methodology
_Included roots. Excluded roots with reasons. How the audit was performed (static, six passes). What was read in full versus sampled. Pre-existing uncommitted changes, if any._

## 3. Technology Stack and Framework Detection
_Table: component · detected value · evidence (file:line)._

## 4. Backend Repository Structure
_Annotated tree of the backend, plus size (source files per module)._

## 5. Actual Software Architecture
_The architecture as implemented, in prose, with an overall Mermaid diagram. If the project declares an architecture, compare declared versus implemented._

## 6. Architecture and Layer Separation
_The layers that exist, what lives in each, layer-boundary diagram. State explicitly what is properly separated and what is not._

## 7. Module Inventory and Responsibilities
_Table: module · responsibility · public surface · depends on · separation verdict._

## 8. Dependency and Component Relationships
_Module dependency diagram, edge witnesses, cycles (or the statement that none were found and how that was checked), fan-in/fan-out, hidden coupling. Confirmed versus inferred._

## 9. Request Lifecycle and Processing Flow
_Bootstrap, then a Mermaid sequence or flow diagram of a representative request with file references. Include async paths if present._

## 10. Framework-Specific Assessment
_Laminas MVC, Mezzio or NestJS assessment against the loaded checklist. For another stack, state that no framework-specific checklist applied._

## 11. Architectural Principles and Design Pattern Assessment
_Table: principle or pattern · applicable? · assessment · evidence or finding ID._

## 12. Architectural Strengths
_Specific, with file evidence._

## 13. Detailed Audit Findings
_Every finding in the shared finding format, ordered by severity then ID. If there are none, say so._

## 14. Findings by Severity
_Counts for all five levels, then a table: ID · title · severity · confidence · category._

## 15. Architectural Risk and Technical Debt Assessment
_How the findings compound. Which future changes are cheap, which are expensive, where risk concentrates._

## 16. Prioritized Recommendations
_Ordered list: action · finding IDs addressed · relative effort (S/M/L) · why this position._

## 17. Proposed Architectural Improvement Roadmap
_Phases that can each ship independently, with prerequisites and finding IDs. Recommendations only; this audit changed nothing._

## 18. Audit Coverage and Limitations
_Table: all 18 coverage areas from the methodology · status (Assessed / Partially Assessed / Not Applicable / Not Assessed) · notes or reason. Then: limitations of static analysis for this project, items observed outside this audit's scope, and an evidence-based statement of completeness._
```
