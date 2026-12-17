# Python-PostgreSQL-SQL-Practice

A beginner-friendly, hands-on project to practice PostgreSQL SQL commands from Python using **Psycopg 3**.

## Learning objectives

- Connect Python to PostgreSQL with Psycopg 3.
- Keep database credentials in `.env`.
- Practice DDL, DML, DQL, joins, subqueries and aggregate functions.
- Learn transactions, views, indexes, CTEs and window functions.
- Verify tables and records in pgAdmin.

## Architecture

- `database/connection.py`: reusable connection function.
- `database/setup.py`: creates the practice database.
- `scripts/`: one Python file per SQL topic.
- `main.py`: tests the connection.
- `.env`: local credentials; never commit it.

## 1. Prerequisites

Install:
- Python 3.10 or newer
- PostgreSQL server
- pgAdmin (optional but recommended)
- VS Code (recommended)

Open PowerShell in the project root.

## 2. Create and activate a virtual environment

```powershell
py -m venv .venv
.\.venv\Scripts\Activate.ps1
```

If PowerShell blocks activation, run this for the current terminal only:
```powershell
Set-ExecutionPolicy -Scope Process -ExecutionPolicy Bypass
.\.venv\Scripts\Activate.ps1
```

## 3. Install dependencies

```powershell
python -m pip install --upgrade pip
pip install -r requirements.txt
```

Psycopg 3 is imported as `psycopg`. The `binary` extra installs a convenient precompiled implementation for local learning.

## 4. Configure credentials

Copy the template:
```powershell
Copy-Item .env.example .env
```

Open `.env` and update `DB_PASSWORD` with your PostgreSQL password. Update host, port, username and database name if yours differ.

**Never share `.env` or commit it to GitHub.** `.env.example` contains placeholders and is safe to commit.

## 5. Create the database

```powershell
python -m database.setup
```

The setup script connects to `DB_ADMIN_DB` (normally `postgres`) and creates the database named in `DB_NAME`. Your PostgreSQL user needs permission to create databases.

## 6. Test the connection

```powershell
python main.py
```

Expected result: a `Connected successfully!` message and PostgreSQL version text.

## 7. Run the practice scripts

Run commands from the project root so Python can find the `database` package.

```powershell
python scripts/ddl/01_create_table.py
python scripts/ddl/02_alter_table.py
python scripts/ddl/03_constraints.py

python scripts/dml/01_insert.py
python scripts/dml/02_update.py
python scripts/dml/03_delete.py
python scripts/dml/04_returning_upsert.py

python scripts/dql/01_select.py
python scripts/dql/02_where_operators.py
python scripts/dql/03_order_limit_offset.py
python scripts/dql/04_case_cast.py

python scripts/joins/01_inner_join.py
python scripts/joins/02_left_right_full_join.py
python scripts/joins/03_cross_self_join.py

python scripts/subqueries/01_subquery_where.py
python scripts/subqueries/02_subquery_from_exists.py
python scripts/aggregates/01_aggregate_functions.py

python scripts/transactions/01_commit_rollback.py
python scripts/advanced/01_views_indexes.py
python scripts/advanced/02_cte_window.py
```

Recommended order: create tables → insert sample data → select/filter → update/delete → joins → subqueries → aggregates → transactions → advanced topics.

Some scripts depend on earlier scripts. Run them in the order above. The sample insert script uses `ON CONFLICT DO NOTHING`, so rerunning it does not duplicate the sample department or employee.

## 8. Verify in pgAdmin

1. Open pgAdmin and connect to your PostgreSQL server.
2. Expand **Databases → sql_practice_db → Schemas → public → Tables**.
3. Right-click **Tables → Refresh**.
4. Open a table's **View/Edit Data → All Rows** to inspect records.
5. Expand **Views** to find `employee_department_view` after running the advanced view script.

You can also run:
```sql
SELECT * FROM departments;
SELECT * FROM employees;
SELECT * FROM employee_department_view;
```

## Folder structure

```text
Python-PostgreSQL-SQL-Practice/
├── database/
│   ├── __init__.py
│   ├── connection.py
│   └── setup.py
├── scripts/
│   ├── ddl/
│   ├── dml/
│   ├── dql/
│   ├── joins/
│   ├── subqueries/
│   ├── aggregates/
│   ├── transactions/
│   └── advanced/
├── .env.example
├── .gitignore
├── main.py
├── requirements.txt
└── README.md
```

## SQL topic checklist

### DDL — Data Definition Language
- `CREATE TABLE`
- `ALTER TABLE` — add/rename/alter/drop columns
- Constraints — primary key, foreign key, unique, not null, check, default
- `TRUNCATE TABLE`
- `DROP TABLE`

### DML — Data Manipulation Language
- `INSERT`
- Insert multiple rows
- `UPDATE`
- `DELETE`
- `RETURNING`
- `ON CONFLICT` (UPSERT)

### DQL — Data Query Language
- `SELECT`, `DISTINCT`, aliases
- `WHERE`, `AND`, `OR`, `NOT`
- `IN`, `BETWEEN`, `LIKE` / `ILIKE`
- `IS NULL`
- `ORDER BY`, `LIMIT`, `OFFSET`
- `CASE`, `CAST`

### Joins
- `INNER JOIN`
- `LEFT JOIN`
- `RIGHT JOIN`
- `FULL OUTER JOIN`
- `CROSS JOIN`
- Self join

### Subqueries
- Scalar subquery
- Subquery in `WHERE`
- Subquery in `FROM`
- `EXISTS` / `NOT EXISTS`

### Aggregate functions
- `COUNT`, `SUM`, `AVG`, `MIN`, `MAX`
- `GROUP BY`
- `HAVING`

### Additional PostgreSQL practice
- Transactions: commit and rollback
- Views and indexes
- `EXPLAIN`
- CTE (`WITH`)
- Window functions: `RANK() OVER (...)`

## Important Psycopg 3 practices

### Always use parameters for values

Correct:
```python
cur.execute("SELECT * FROM employees WHERE email = %s;", ("asha@example.com",))
```

Incorrect:
```python
# Do not build SQL by concatenating user input.
cur.execute("SELECT * FROM employees WHERE email = '" + email + "';")
```

Psycopg 3 uses `%s` placeholders for values. Do not put quotes around the placeholder. SQL identifiers (table/column names) need safe identifier composition with `psycopg.sql.Identifier`; they cannot be passed as ordinary value parameters.

### Transactions

A Psycopg connection context commits when the block completes successfully and rolls back if an exception escapes the block. Use transactions deliberately, especially for update/delete practice.

### Safe practice

Use this learning database only. `DROP`, `TRUNCATE`, and broad `UPDATE`/`DELETE` statements can permanently remove or change data. Check the target rows with `SELECT` first and use a `WHERE` clause where appropriate.

## GitHub commands

```powershell
git init
git add .
git status
git commit -m "Add Python PostgreSQL SQL practice project"
git branch -M main
git remote add origin https://github.com/YOUR-USERNAME/Python-PostgreSQL-SQL-Practice.git
git push -u origin main
```

Before committing, confirm `.env` is ignored:
```powershell
git status --ignored
```
