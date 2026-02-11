from contextlib import asynccontextmanager
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from app.db.session import init_db
from app.api.v1 import auth, problems, sessions, telemetry, submissions, metrics, drills
from app.api.v1 import languages, typing_sessions, typing_submission, user_history


@asynccontextmanager
async def lifespan(app: FastAPI):
    await init_db()
    await seed_problems()
    await seed_snippets()
    yield


app = FastAPI(
    title="Syntax - Programming Typing Fluency Platform",
    description="Master programming syntax through timed typing practice with progressive complexity",
    version="1.0.0",
    lifespan=lifespan,
)

app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:5173", "http://localhost:3000"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Legacy endpoints (keep for backward compatibility if needed)
app.include_router(auth.router, prefix="/api/v1")
app.include_router(problems.router, prefix="/api/v1")
app.include_router(sessions.router, prefix="/api/v1")
app.include_router(telemetry.router, prefix="/api/v1")
app.include_router(submissions.router, prefix="/api/v1")
app.include_router(metrics.router, prefix="/api/v1")
app.include_router(drills.router, prefix="/api/v1")

# New typing fluency endpoints
app.include_router(languages.router, prefix="/api/v1")
app.include_router(typing_sessions.router, prefix="/api/v1")
app.include_router(typing_submission.router, prefix="/api/v1")
app.include_router(user_history.router, prefix="/api/v1")


@app.get("/health")
async def health():
    return {"status": "ok"}


async def seed_problems():
    """Seed initial problems if database is empty."""
    from sqlalchemy import select
    from app.db.session import async_session_factory
    from app.models.problem import Problem

    async with async_session_factory() as db:
        result = await db.execute(select(Problem).limit(1))
        if result.scalar_one_or_none():
            return

        # Assessment problems
        problems = [
            Problem(
                slug="two-sum",
                title="Two Sum",
                description="""Given a list of integers and a target sum, find two numbers that add up to the target.

Print the indices of the two numbers (0-indexed), separated by a space.

**Input:**
- First line: space-separated integers
- Second line: target sum

**Output:**
- Two indices separated by space

**Example:**
Input:
2 7 11 15
9

Output:
0 1""",
                starter_code="# Read input and solve\n",
                test_cases=[
                    {"input": "2 7 11 15\n9", "expected": "0 1"},
                    {"input": "3 2 4\n6", "expected": "1 2"},
                    {"input": "3 3\n6", "expected": "0 1"},
                ],
                time_limit_sec=900,
                difficulty="easy",
            ),
            Problem(
                slug="reverse-string",
                title="Reverse String",
                description="""Reverse the input string and print it.

**Input:**
- A single line string

**Output:**
- The reversed string

**Example:**
Input:
hello

Output:
olleh""",
                starter_code="# Read and reverse\n",
                test_cases=[
                    {"input": "hello", "expected": "olleh"},
                    {"input": "Python", "expected": "nohtyP"},
                    {"input": "a", "expected": "a"},
                ],
                time_limit_sec=600,
                difficulty="easy",
            ),
            Problem(
                slug="fizzbuzz",
                title="FizzBuzz",
                description="""Print numbers from 1 to n, but:
- For multiples of 3, print "Fizz"
- For multiples of 5, print "Buzz"
- For multiples of both 3 and 5, print "FizzBuzz"

**Input:**
- A single integer n

**Output:**
- Numbers/words on separate lines

**Example:**
Input:
15

Output:
1
2
Fizz
4
Buzz
Fizz
7
8
Fizz
Buzz
11
Fizz
13
14
FizzBuzz""",
                starter_code="n = int(input())\n",
                test_cases=[
                    {"input": "5", "expected": "1\n2\nFizz\n4\nBuzz"},
                    {
                        "input": "15",
                        "expected": "1\n2\nFizz\n4\nBuzz\nFizz\n7\n8\nFizz\nBuzz\n11\nFizz\n13\n14\nFizzBuzz",
                    },
                ],
                time_limit_sec=600,
                difficulty="easy",
            ),
        ]

        # Drill problems - syntax fluency
        drills = [
            Problem(
                slug="drill-list-comprehension",
                title="List Comprehension Practice",
                description="""Convert the following loop to a list comprehension.

Given a list of numbers, return a new list with only even numbers doubled.

**Input:**
- Space-separated integers

**Output:**
- Space-separated results

**Example:**
Input:
1 2 3 4 5 6

Output:
4 8 12""",
                starter_code="numbers = list(map(int, input().split()))\n# Use list comprehension\n",
                test_cases=[
                    {"input": "1 2 3 4 5 6", "expected": "4 8 12"},
                    {"input": "2 4 6", "expected": "4 8 12"},
                    {"input": "1 3 5", "expected": ""},
                ],
                time_limit_sec=300,
                difficulty="easy",
                is_drill=True,
                drill_category="syntax_fluency",
            ),
            Problem(
                slug="drill-dict-operations",
                title="Dictionary Operations",
                description="""Count character frequencies in a string.

**Input:**
- A single line string (lowercase letters only)

**Output:**
- Characters and counts, sorted by character, format: "char:count" space-separated

**Example:**
Input:
hello

Output:
e:1 h:1 l:2 o:1""",
                starter_code="s = input()\n",
                test_cases=[
                    {"input": "hello", "expected": "e:1 h:1 l:2 o:1"},
                    {"input": "aaa", "expected": "a:3"},
                    {"input": "abc", "expected": "a:1 b:1 c:1"},
                ],
                time_limit_sec=300,
                difficulty="easy",
                is_drill=True,
                drill_category="syntax_fluency",
            ),
            Problem(
                slug="drill-decomposition",
                title="Function Decomposition",
                description="""Implement helper functions to solve this problem:

Find the sum of squares of even numbers in a list.

You MUST define and use these functions:
- is_even(n): returns True if n is even
- square(n): returns n squared
- sum_of_squares_of_evens(numbers): uses the above functions

**Input:**
- Space-separated integers

**Output:**
- A single integer

**Example:**
Input:
1 2 3 4 5

Output:
20""",
                starter_code="def is_even(n):\n    pass\n\ndef square(n):\n    pass\n\ndef sum_of_squares_of_evens(numbers):\n    pass\n\nnumbers = list(map(int, input().split()))\nprint(sum_of_squares_of_evens(numbers))\n",
                test_cases=[
                    {"input": "1 2 3 4 5", "expected": "20"},
                    {"input": "2 4 6", "expected": "56"},
                    {"input": "1 3 5", "expected": "0"},
                ],
                time_limit_sec=300,
                difficulty="easy",
                is_drill=True,
                drill_category="decomposition",
            ),
        ]

        db.add_all(problems + drills)
        await db.commit()


async def seed_snippets():
    """Seed typing fluency snippets if database is empty."""
    from sqlalchemy import select
    from app.db.session import async_session_factory
    from app.models.snippet import Snippet
    from app.data.snippets import SNIPPET_LIBRARY, calculate_snippet_metadata

    async with async_session_factory() as db:
        result = await db.execute(select(Snippet).limit(1))
        if result.scalar_one_or_none():
            return

        snippets = []
        for language, language_snippets in SNIPPET_LIBRARY.items():
            for snippet_data in language_snippets:
                metadata = calculate_snippet_metadata(snippet_data["content"])

                snippet = Snippet(
                    language=language,
                    complexity_level=snippet_data["complexity"],
                    content=snippet_data["content"],
                    symbol_density=metadata["symbol_density"],
                    nesting_depth=metadata["nesting_depth"],
                    line_count=metadata["line_count"],
                    char_count=metadata["char_count"],
                    tags=snippet_data["tags"],
                )
                snippets.append(snippet)

        db.add_all(snippets)
        await db.commit()
        print(
            f"Seeded {len(snippets)} code snippets across {len(SNIPPET_LIBRARY)} languages"
        )
