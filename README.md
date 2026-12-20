# ApexDB Mentor

Team Apex built this SQL workspace so students can try a query, inspect the result and see how tables relate. Students can edit their own SQLite database while a separate CollegeDB stays available for read-only practice.

**React · TypeScript · Python · FastAPI · SQLite**

**[Run SQL in your browser](https://o5pratik.github.io/pratik-raj-cyber-portfolio/demos/apex/)** · [48-second walkthrough](https://o5pratik.github.io/pratik-raj-cyber-portfolio/media/apex.mp4) · [Automated checks](https://github.com/o5pratik/ai-dbms-virtual-mentor/actions/workflows/checks.yml)

Try changing the score threshold or joining the Student and Department tables. The sample database resets at each step. No account is required.

<a href="https://o5pratik.github.io/pratik-raj-cyber-portfolio/demos/apex/"><img src="https://o5pratik.github.io/pratik-raj-cyber-portfolio/media/apex-3.png" alt="Editable join and SQLite results" width="690"></a>

[Architecture](docs/architecture.md) · [Local setup](#prerequisites) · [Hosted lab](https://apexdb-mentor-team-apex.pratik02raj.chatgpt.site/) (ChatGPT sign-in required)

## Explore the code

- **Run a query** — Follow the [local execution route](backend/routes/execute.py) into the [SQL executor](backend/sql_executor.py) and [its tests](backend/tests/test_sql_executor.py).
- **Visualize a schema** — Compare the [DDL analyzer](backend/ddl_schema_analyzer.py) with the [interactive ER diagram](frontend/src/components/ErDiagram.tsx).
- **Explain a result** — Review the [tutor implementation](backend/ai_tutor.py) and [test cases](backend/tests/test_ai_tutor.py).

## At a glance

- **Editable SQL lab:** run multi-statement scripts in a browser-isolated SQLite workspace and inspect the resulting tables.
- **Learning tools:** schema exploration, ER diagrams, guided SQL challenges, query plans, and progress tracking.
- **AI assistance:** optional Groq-backed explanations with a built-in fallback; suggested SQL is reviewed before it runs.
- **Project structure:** React/TypeScript frontend, local FastAPI backend, and hosted API routes. See [the architecture notes](docs/architecture.md) for the request flow and security boundary.

## Architecture

```mermaid
flowchart LR
    A[React editor] --> B[Editable lab]
    B --> C[Browser worker with SQLite]
    A --> D[Read-only practice]
    D --> E[FastAPI or hosted API]
    E --> F[CollegeDB]
    A --> G[Tutor request]
    G --> H[Explanation or built-in fallback]
```

- **Frontend:** React, TypeScript, Tailwind CSS, Monaco Editor, Vinext/Vite
- **Local backend:** Python, FastAPI, Pydantic
- **Hosted backend:** same-origin Vinext API route on Cloudflare Workers
- **Database:** local SQLite (`database/college.db`) and hosted D1/SQLite CollegeDB
- **AI tutor:** optional server-side Groq integration with a deterministic built-in tutor fallback
- **AI GATE quiz:** topic-based, original GATE-style DBMS MCQs with selectable difficulty, automatic scoring, solution explanations, and a built-in fallback bank
- **Topic-wise PYQ practice:** a searchable, filterable bank of 38 paraphrased GATE-pattern DBMS questions with instant checking, explanations, shuffle, and progressive loading
- **Student leaderboard:** account-linked rankings across AI quizzes and saved PYQ sessions, with points, accuracy, session counts, and a perfect-score bonus
- **Schema intelligence:** entity, column, primary-key, foreign-key, constraint, and cardinality analysis
- **Schema Lab:** analyze custom `CREATE TABLE` statements and explore the result as table cards or an interactive ER diagram
- **Query intelligence:** deterministic logical execution plans with clickable SQL stages, complexity, concepts, and learning tips
- **Editor intelligence:** CollegeDB-aware completions and hover help, live diagnostics, SQL formatting, and keyboard shortcuts
- **Planner intelligence:** database-native `EXPLAIN QUERY PLAN` output with scans, index lookups, temporary structures, and warnings
- **Adaptive learning:** 12 lessons across SQL basics, querying, database design, and transactions with runnable challenges, hints, quick checks, and mentor explanations
- **Skill analytics:** concept mastery, weak-area recommendations, practice coverage, and recurring error patterns derived from query history
- **Productivity:** D1-backed history, saved SQL, learning progress, practice analytics, and CSV/JSON export
- **Student identity:** ChatGPT sign-in with server-enforced ownership for every persisted learning record
- **Two-mode SQL Playground:** query the protected CollegeDB or switch in place to a browser-isolated editable copy for tables, rows, schema changes, and transactions
- **Editable Playground:** a clean SQLite workspace where each program creates its own schema, with a rerunnable starter, multi-statement execution, `.db`/`.sqlite` import, reset, recovery, export, and a matching live ER diagram
- **Editable AI Mentor:** Ask free-form DBMS doubts in the right panel and receive schema-aware guidance, next steps, cautions, and optional SQL that never runs without approval
- **Mentor conversations:** Ask follow-up questions, reopen recent answers after refreshing, and clear a conversation without affecting another student's history
- **Guided follow-ups:** Continue from every mentor answer with three contextual next questions that remain attached to saved conversation history
- **Challenge grader:** six guided SQL tasks evaluated against a fresh seed without changing the learner's editable database
- **Challenge progress:** D1-backed attempt and completion sync with automatic device merging, offline fallback, progress percentage, and reset controls
- **Mastery insights:** challenge accuracy, attempt totals, first-try wins, personalized retry recommendations, and three milestone badges
- **Progressive coaching:** stronger retry hints and reviewed solution reveal after three failed challenge checks
- **Security:** server-only AI credentials, read-only SQLite connection, statement authorizer, row and execution limits

The web entry points are in `app/` for the Sites-compatible Vite runtime. Reusable product UI and services are in `frontend/src/`. Hosted API routes live under `app/api/`; matching local FastAPI implementations are separated under `backend/`.

See [docs/architecture.md](docs/architecture.md) for the request flow and security boundary.

## Prerequisites

- Node.js 22.13 or newer
- Python 3.11 or newer

## Install

```powershell
npm ci
python -m venv .venv
.venv\Scripts\Activate.ps1
python -m pip install -r backend\requirements.txt
```

Copy the example environment files if you need to change local ports:

```powershell
Copy-Item .env.example .env.local
Copy-Item backend\.env.example backend\.env
```

`NEXT_PUBLIC_API_URL` is optional. Leave it unset to use the hosted same-origin APIs, or set it to `http://localhost:8000` to use FastAPI during local development. `GROQ_API_KEY` is optional and must remain server-side. Without it, tutor features use the built-in fallback. `GROQ_MODEL` defaults to `openai/gpt-oss-120b`.

## Run locally

Start the API in one terminal:

```powershell
uvicorn backend.main:app --reload --port 8000
```

Start the frontend in another terminal:

```powershell
npm run dev
```

Open the local URL printed by the frontend. Run the starter query with the **Run** button or `Ctrl + Enter`.

## API

### `GET /api/health`

Returns the service and CollegeDB status.

### `POST /api/execute`

Request:

```json
{ "query": "SELECT * FROM Student;" }
```

Successful response:

```json
{
  "success": true,
  "columns": ["student_id", "name", "marks", "dept_id"],
  "rows": [[1, "Rahul Sharma", 85, 1]],
  "row_count": 1,
  "execution_time": 1.4,
  "error": null
}
```

Only read-only learning queries are accepted. Destructive statements return a safe `400` response.

### Tutor APIs

- `POST /api/explain` accepts `query` and an optional `result_summary`.
- `POST /api/suggest` accepts an `instruction` and optional `current_sql`.
- `POST /api/fix` accepts `query`, an optional `database_error`, and optional Write Lab `mode` and `schema` context.
- `POST /api/analyze-query` accepts `query` and returns its logical execution flow.
- `POST /api/analyze-schema` accepts SQL DDL and returns detected entities, attributes, constraints, and relationships.
- `POST /api/query-plan` accepts a read-only query and returns SQLite planner operations.
- `POST /api/quiz` accepts a DBMS topic, difficulty, and question count, then returns original GATE-style MCQs with answers and explanations.
- `GET/POST /api/leaderboard` reads student rankings or records a validated AI Quiz/PYQ practice score.
- `GET /api/schema` returns tables, columns, constraints, row counts, and relationships.
- `GET/DELETE /api/history` lists or clears the latest 100 query attempts.
- `GET/POST/DELETE /api/saved` manages reusable read-only queries.
- `GET/POST /api/progress` reads and updates guided-learning progress.
- `GET/PUT/DELETE /api/challenge-progress` synchronizes or clears graded Write Lab challenge progress.

Each response includes a `source` field (`groq` or `built-in`) so the interface reports which tutor answered.

## Database setup

Local CollegeDB is created and seeded automatically when FastAPI starts. The hosted D1 database is initialized through `drizzle/0000_college_schema.sql` during deployment. Both contain `Student`, `Course`, `Teacher`, `Department`, and `Enrollment`.

SQL Workspace starts in **Editable SQL** mode using a clean `ProgramDB` inside a Web Worker. Only tables created or imported by the learner appear in its live ER diagram, so the diagram always represents the current program. It can open SQLite files up to 20 MB and run SQLite `CREATE`, `ALTER`, `DROP`, `INSERT`, `UPDATE`, `DELETE`, transactions, PRAGMA, selected statements, and multi-statement scripts without damaging the master CollegeDB. Successful table changes open the refreshed ER diagram automatically; query results remain in Output. Local recovery and `.sqlite` export preserve learner work. The protected CollegeDB remains available from the mode switch for read-only reference queries and powers an isolated copy used only by the challenge grader. Vendor-specific MySQL, PostgreSQL, Oracle, or SQL Server procedures still require their matching database engine.

## Tests and build

The [SQL lab workflow](.github/workflows/checks.yml) checks the Python backend, browser SQL and per-user state. It also verifies that the tracked sample database stays unchanged.

```powershell
python -m unittest discover -s backend\tests -v
npm run test:sql-lab
npm run test:user-isolation
npm run build
```

<details>
<summary>Development history and roadmap</summary>

1. **Completed — Phase 2:** AI explanations, natural-language suggestions, and error fixes.
2. **Completed — Phase 3:** schema analyzer, entity/key detection, ER diagrams, relationships, and cardinality.
3. **Completed — Phase 4:** query history, saved queries, analytics, export, and learning topics.
4. **Completed — Phase 5:** query analysis, interactive execution flow, and database messages.
5. **Completed — Phase 6:** custom DDL schema analysis and pannable, zoomable ER diagrams.
6. **Completed — Phase 7:** schema-aware SQL editing and real SQLite execution plans.
7. **Completed — Phase 8:** expanded curriculum, interactive quick checks, and adaptive skill analytics.
8. **Completed — Phase 9:** isolated SQLite write sandbox with reset, export, schema inspection, multi-statement execution, transactions, and timeout protection.
9. **Completed — Phase 10:** SQLite file import, validation, current-file labeling, and highlighted-statement execution.
10. **Completed — Phase 11:** PracticeDB error explanations, schema-aware safe corrections, and review-before-apply mentor fixes.
11. **Completed — Phase 12:** automatic local PracticeDB snapshots, SQL draft recovery, and reset-safe saved state.
12. **Completed — Phase 13:** pre-run database checkpoints and one-click undo for scripts, resets, and SQLite imports.
13. **Completed — Phase 14:** guided SQL challenges, isolated result-based grading, targeted feedback, and starter hints.
14. **Completed — Phase 15:** persistent challenge attempts, completion badges, progress tracking, and reset controls.
15. **Completed — Phase 16:** six-level challenge path covering filtering, sorting, joins, aggregation, and subqueries with guided next-step navigation.
16. **Completed — Phase 17:** progressive retry hints, backward-compatible failure tracking, and reviewed solution reveal after three failed checks.
17. **Completed — Phase 18:** cloud-synced challenge attempts and completions with automatic local merging and an offline device fallback.
18. **Completed — Phase 19:** challenge mastery insights, personalized retry recommendations, and milestone achievement badges.
19. **Completed — Phase 20:** in-place Playground mode switching between protected CollegeDB queries and an editable SQLite workspace with DDL, DML, recovery, reset, import, and export.
20. **Completed — Phase 21:** live ER diagrams for editable schemas, generated from current SQLite metadata with primary keys, foreign keys, row counts, and relationship links.
21. **Completed — Phase 22:** actionable editable ER entities with selected-table metadata, key badges, and one-click safe query loading.
22. **Completed — Phase 23:** searchable and filterable query history, searchable saved SQL with copy actions, and direct table queries from Schema Explorer.
23. **Completed — Phase 24:** ChatGPT sign-in, student identity in the workspace, and server-enforced isolation for history, saved SQL, lesson progress, and challenge progress.
24. **Completed — Phase 25:** contextual AI doubt assistance in ProgramDB with current-script, current-schema, and latest-error awareness plus review-before-run SQL examples.
25. **Completed — Phase 26:** persistent, account-isolated AI Mentor conversations with follow-up context, recent-history recovery, and clear-history controls.
26. **Completed — Phase 27:** contextual next-question suggestions for every AI Mentor answer, including persistence with account-isolated conversation history.
27. **Completed — Phase 28:** editable-first landing, simplified navigation and actions, prioritized Output and ER Diagram, and automatic ER refresh after table changes.
28. **Completed — Phase 29:** clean program-scoped SQLite workspace whose ER diagram contains only the learner's tables, while CollegeDB remains isolated for reference and challenge grading.
29. **Completed — Phase 30:** rerunnable starter SQL that preserves existing tables and rows, plus automatic upgrade of the earlier starter draft.
30. **Completed — Phase 31:** AI-generated GATE-style DBMS practice quizzes with topic and difficulty controls, automatic scoring, explanations, and offline fallback questions.
31. **Completed — Phase 32:** horizontal primary navigation and a topic-wise GATE PYQ practice bank with 38 questions, filters, search, shuffle, scoring, and explanations.
32. **Completed — Phase 33:** shared student leaderboard with account-linked quiz submissions, points, accuracy, session totals, podium cards, and perfect-score bonuses.

</details>
