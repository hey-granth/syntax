"""
Snippet library with progressive difficulty for multiple programming languages.
Each snippet is categorized by complexity (1-10) and tagged with characteristics.
"""

SNIPPET_LIBRARY = {
    "python": [
        # Complexity 1: Basic syntax
        {
            "complexity": 1,
            "content": "x = 5\ny = 10",
            "tags": {"constructs": ["assignment"], "symbols": ["alphanumeric"]},
        },
        {
            "complexity": 1,
            "content": 'name = "Alice"\nage = 25',
            "tags": {"constructs": ["assignment", "string"], "symbols": ["quotes"]},
        },
        {
            "complexity": 1,
            "content": "a = 10\nb = 20\nc = a + b",
            "tags": {
                "constructs": ["assignment", "arithmetic"],
                "symbols": ["operators"],
            },
        },
        # Complexity 2: Simple control flow
        {
            "complexity": 2,
            "content": "if x > 5:\n    print(x)",
            "tags": {
                "constructs": ["conditional"],
                "symbols": ["brackets", "operators"],
            },
        },
        {
            "complexity": 2,
            "content": "for i in range(10):\n    print(i)",
            "tags": {"constructs": ["loop"], "symbols": ["brackets"]},
        },
        {
            "complexity": 2,
            "content": "items = [1, 2, 3]\nfor item in items:\n    print(item)",
            "tags": {"constructs": ["loop", "list"], "symbols": ["brackets"]},
        },
        # Complexity 3: Functions and lists
        {
            "complexity": 3,
            "content": "def greet(name):\n    return f'Hello, {name}'",
            "tags": {
                "constructs": ["function", "fstring"],
                "symbols": ["brackets", "quotes"],
            },
        },
        {
            "complexity": 3,
            "content": "numbers = [1, 2, 3, 4, 5]\nsquares = [n**2 for n in numbers]",
            "tags": {
                "constructs": ["list_comprehension"],
                "symbols": ["brackets", "operators"],
            },
        },
        {
            "complexity": 3,
            "content": "data = {'name': 'Bob', 'age': 30}\nprint(data['name'])",
            "tags": {"constructs": ["dict"], "symbols": ["brackets", "quotes"]},
        },
        # Complexity 4: Nested structures
        {
            "complexity": 4,
            "content": "def factorial(n):\n    if n <= 1:\n        return 1\n    return n * factorial(n-1)",
            "tags": {
                "constructs": ["function", "recursion", "conditional"],
                "symbols": ["brackets", "operators"],
            },
        },
        {
            "complexity": 4,
            "content": "matrix = [[1, 2], [3, 4]]\nfor row in matrix:\n    for val in row:\n        print(val)",
            "tags": {"constructs": ["nested_loop", "list"], "symbols": ["brackets"]},
        },
        {
            "complexity": 4,
            "content": "result = [x*y for x in range(3) for y in range(3)]",
            "tags": {
                "constructs": ["nested_comprehension"],
                "symbols": ["brackets", "operators"],
            },
        },
        # Complexity 5: Classes and exceptions
        {
            "complexity": 5,
            "content": "class Person:\n    def __init__(self, name):\n        self.name = name\n    \n    def greet(self):\n        return f'Hi, {self.name}'",
            "tags": {
                "constructs": ["class", "method"],
                "symbols": ["brackets", "special"],
            },
        },
        {
            "complexity": 5,
            "content": "try:\n    result = 10 / 0\nexcept ZeroDivisionError:\n    print('Cannot divide by zero')",
            "tags": {"constructs": ["exception"], "symbols": ["brackets"]},
        },
        {
            "complexity": 5,
            "content": "numbers = [1, 2, 3]\nfiltered = list(filter(lambda x: x > 1, numbers))",
            "tags": {
                "constructs": ["lambda", "filter"],
                "symbols": ["brackets", "operators"],
            },
        },
        # Complexity 6: Decorators and generators
        {
            "complexity": 6,
            "content": "def timer(func):\n    def wrapper(*args):\n        print('Starting')\n        return func(*args)\n    return wrapper",
            "tags": {
                "constructs": ["decorator", "closure"],
                "symbols": ["brackets", "special"],
            },
        },
        {
            "complexity": 6,
            "content": "def fibonacci():\n    a, b = 0, 1\n    while True:\n        yield a\n        a, b = b, a + b",
            "tags": {"constructs": ["generator"], "symbols": ["operators"]},
        },
        {
            "complexity": 6,
            "content": "@dataclass\nclass Point:\n    x: int\n    y: int\n    \n    def distance(self):\n        return (self.x**2 + self.y**2)**0.5",
            "tags": {
                "constructs": ["dataclass", "type_hints"],
                "symbols": ["special", "brackets", "operators"],
            },
        },
        # Complexity 7: Context managers and async
        {
            "complexity": 7,
            "content": "with open('file.txt', 'r') as f:\n    content = f.read()\n    lines = content.split('\\n')",
            "tags": {
                "constructs": ["context_manager"],
                "symbols": ["brackets", "quotes", "special"],
            },
        },
        {
            "complexity": 7,
            "content": "async def fetch_data(url):\n    async with session.get(url) as response:\n        return await response.json()",
            "tags": {
                "constructs": ["async", "context_manager"],
                "symbols": ["brackets"],
            },
        },
        {
            "complexity": 7,
            "content": "class FileHandler:\n    def __enter__(self):\n        return self\n    \n    def __exit__(self, *args):\n        self.cleanup()",
            "tags": {
                "constructs": ["class", "magic_methods"],
                "symbols": ["brackets", "special"],
            },
        },
        # Complexity 8: Advanced patterns
        {
            "complexity": 8,
            "content": "def memoize(func):\n    cache = {}\n    def wrapper(*args):\n        if args not in cache:\n            cache[args] = func(*args)\n        return cache[args]\n    return wrapper",
            "tags": {
                "constructs": ["decorator", "closure", "dict"],
                "symbols": ["brackets", "special"],
            },
        },
        {
            "complexity": 8,
            "content": "from typing import List, Optional\n\ndef process(data: List[Optional[int]]) -> dict:\n    return {i: v for i, v in enumerate(data) if v}",
            "tags": {
                "constructs": ["type_hints", "dict_comprehension"],
                "symbols": ["brackets", "operators"],
            },
        },
        {
            "complexity": 8,
            "content": "class Singleton(type):\n    _instances = {}\n    def __call__(cls, *args, **kwargs):\n        if cls not in cls._instances:\n            cls._instances[cls] = super().__call__(*args, **kwargs)\n        return cls._instances[cls]",
            "tags": {"constructs": ["metaclass"], "symbols": ["brackets", "special"]},
        },
        # Complexity 9: Complex algorithms
        {
            "complexity": 9,
            "content": "def quicksort(arr):\n    if len(arr) <= 1:\n        return arr\n    pivot = arr[len(arr) // 2]\n    left = [x for x in arr if x < pivot]\n    middle = [x for x in arr if x == pivot]\n    right = [x for x in arr if x > pivot]\n    return quicksort(left) + middle + quicksort(right)",
            "tags": {
                "constructs": ["recursion", "comprehension"],
                "symbols": ["brackets", "operators"],
            },
        },
        {
            "complexity": 9,
            "content": "@lru_cache(maxsize=None)\ndef dp_solution(n, k):\n    if n == 0:\n        return 1\n    return sum(dp_solution(n-i, k) for i in range(1, min(k, n)+1))",
            "tags": {
                "constructs": ["decorator", "recursion", "generator"],
                "symbols": ["brackets", "operators", "special"],
            },
        },
        # Complexity 10: Advanced meta-programming
        {
            "complexity": 10,
            "content": "def create_class(name, attrs):\n    def __init__(self, **kwargs):\n        for k, v in kwargs.items():\n            setattr(self, k, v)\n    \n    attrs['__init__'] = __init__\n    return type(name, (object,), attrs)",
            "tags": {
                "constructs": ["meta", "closure"],
                "symbols": ["brackets", "special"],
            },
        },
        {
            "complexity": 10,
            "content": "class Observable:\n    def __init__(self):\n        self._observers = []\n    \n    def attach(self, observer):\n        if observer not in self._observers:\n            self._observers.append(observer)\n    \n    def notify(self, *args, **kwargs):\n        for observer in self._observers:\n            observer.update(*args, **kwargs)",
            "tags": {
                "constructs": ["class", "pattern"],
                "symbols": ["brackets", "special"],
            },
        },
    ],
    "javascript": [
        # Complexity 1
        {
            "complexity": 1,
            "content": "let x = 5;\nlet y = 10;",
            "tags": {"constructs": ["variable"], "symbols": ["delimiters"]},
        },
        {
            "complexity": 1,
            "content": 'const name = "Alice";\nconst age = 25;',
            "tags": {
                "constructs": ["const", "string"],
                "symbols": ["quotes", "delimiters"],
            },
        },
        # Complexity 2
        {
            "complexity": 2,
            "content": "if (x > 5) {\n  console.log(x);\n}",
            "tags": {
                "constructs": ["conditional"],
                "symbols": ["brackets", "operators", "delimiters"],
            },
        },
        {
            "complexity": 2,
            "content": "for (let i = 0; i < 10; i++) {\n  console.log(i);\n}",
            "tags": {
                "constructs": ["loop"],
                "symbols": ["brackets", "operators", "delimiters"],
            },
        },
        # Complexity 3
        {
            "complexity": 3,
            "content": "function greet(name) {\n  return `Hello, ${name}`;\n}",
            "tags": {
                "constructs": ["function", "template_literal"],
                "symbols": ["brackets", "special"],
            },
        },
        {
            "complexity": 3,
            "content": "const numbers = [1, 2, 3, 4, 5];\nconst squares = numbers.map(n => n ** 2);",
            "tags": {
                "constructs": ["arrow_function", "array_method"],
                "symbols": ["brackets", "operators"],
            },
        },
        # Complexity 4
        {
            "complexity": 4,
            "content": "const factorial = (n) => {\n  if (n <= 1) return 1;\n  return n * factorial(n - 1);\n};",
            "tags": {
                "constructs": ["arrow_function", "recursion"],
                "symbols": ["brackets", "operators"],
            },
        },
        {
            "complexity": 4,
            "content": "const { name, age } = person;\nconst { x, y, ...rest } = coordinates;",
            "tags": {
                "constructs": ["destructuring", "spread"],
                "symbols": ["brackets", "special"],
            },
        },
        # Complexity 5
        {
            "complexity": 5,
            "content": "class Person {\n  constructor(name) {\n    this.name = name;\n  }\n  \n  greet() {\n    return `Hi, ${this.name}`;\n  }\n}",
            "tags": {
                "constructs": ["class", "method"],
                "symbols": ["brackets", "special"],
            },
        },
        {
            "complexity": 5,
            "content": "const result = array\n  .filter(x => x > 0)\n  .map(x => x * 2)\n  .reduce((a, b) => a + b, 0);",
            "tags": {
                "constructs": ["chaining", "arrow_function"],
                "symbols": ["brackets", "operators"],
            },
        },
        # Complexity 6
        {
            "complexity": 6,
            "content": "async function fetchData(url) {\n  try {\n    const response = await fetch(url);\n    return await response.json();\n  } catch (error) {\n    console.error(error);\n  }\n}",
            "tags": {
                "constructs": ["async_await", "try_catch"],
                "symbols": ["brackets", "delimiters"],
            },
        },
        {
            "complexity": 6,
            "content": "const memoize = (fn) => {\n  const cache = new Map();\n  return (...args) => {\n    const key = JSON.stringify(args);\n    if (!cache.has(key)) {\n      cache.set(key, fn(...args));\n    }\n    return cache.get(key);\n  };\n};",
            "tags": {
                "constructs": ["closure", "higher_order"],
                "symbols": ["brackets", "operators", "special"],
            },
        },
        # Complexity 7
        {
            "complexity": 7,
            "content": "const pipe = (...fns) => (x) =>\n  fns.reduce((v, f) => f(v), x);",
            "tags": {
                "constructs": ["functional", "spread"],
                "symbols": ["brackets", "operators", "special"],
            },
        },
        {
            "complexity": 7,
            "content": "class EventEmitter {\n  constructor() {\n    this.events = {};\n  }\n  \n  on(event, listener) {\n    if (!this.events[event]) {\n      this.events[event] = [];\n    }\n    this.events[event].push(listener);\n  }\n  \n  emit(event, ...args) {\n    if (this.events[event]) {\n      this.events[event].forEach(listener => listener(...args));\n    }\n  }\n}",
            "tags": {
                "constructs": ["class", "pattern"],
                "symbols": ["brackets", "special"],
            },
        },
        # Complexity 8
        {
            "complexity": 8,
            "content": "const curry = (fn) => {\n  return function curried(...args) {\n    if (args.length >= fn.length) {\n      return fn.apply(this, args);\n    }\n    return (...nextArgs) => curried(...args, ...nextArgs);\n  };\n};",
            "tags": {
                "constructs": ["currying", "closure"],
                "symbols": ["brackets", "special"],
            },
        },
        {
            "complexity": 8,
            "content": "const debounce = (func, delay) => {\n  let timeoutId;\n  return (...args) => {\n    clearTimeout(timeoutId);\n    timeoutId = setTimeout(() => {\n      func.apply(this, args);\n    }, delay);\n  };\n};",
            "tags": {
                "constructs": ["closure", "timing"],
                "symbols": ["brackets", "delimiters", "special"],
            },
        },
        # Complexity 9
        {
            "complexity": 9,
            "content": "function* fibonacci() {\n  let [a, b] = [0, 1];\n  while (true) {\n    yield a;\n    [a, b] = [b, a + b];\n  }\n}",
            "tags": {
                "constructs": ["generator", "destructuring"],
                "symbols": ["brackets", "operators", "special"],
            },
        },
        {
            "complexity": 9,
            "content": "const deepClone = (obj) => {\n  if (obj === null || typeof obj !== 'object') {\n    return obj;\n  }\n  if (Array.isArray(obj)) {\n    return obj.map(item => deepClone(item));\n  }\n  return Object.fromEntries(\n    Object.entries(obj).map(([k, v]) => [k, deepClone(v)])\n  );\n};",
            "tags": {
                "constructs": ["recursion", "array_methods"],
                "symbols": ["brackets", "operators"],
            },
        },
        # Complexity 10
        {
            "complexity": 10,
            "content": "const createStore = (reducer) => {\n  let state;\n  let listeners = [];\n  \n  const getState = () => state;\n  \n  const dispatch = (action) => {\n    state = reducer(state, action);\n    listeners.forEach(listener => listener());\n  };\n  \n  const subscribe = (listener) => {\n    listeners.push(listener);\n    return () => {\n      listeners = listeners.filter(l => l !== listener);\n    };\n  };\n  \n  dispatch({});\n  return { getState, dispatch, subscribe };\n};",
            "tags": {
                "constructs": ["closure", "pattern"],
                "symbols": ["brackets", "delimiters", "special"],
            },
        },
    ],
    "java": [
        # Complexity 1
        {
            "complexity": 1,
            "content": "int x = 5;\nint y = 10;",
            "tags": {"constructs": ["variable"], "symbols": ["delimiters"]},
        },
        {
            "complexity": 1,
            "content": "String name = \"Alice\";\nint age = 25;",
            "tags": {"constructs": ["variable", "string"], "symbols": ["quotes", "delimiters"]},
        },
        # Complexity 2
        {
            "complexity": 2,
            "content": "if (x > 5) {\n    System.out.println(x);\n}",
            "tags": {"constructs": ["conditional"], "symbols": ["brackets", "delimiters"]},
        },
        {
            "complexity": 2,
            "content": "for (int i = 0; i < 10; i++) {\n    System.out.println(i);\n}",
            "tags": {"constructs": ["loop"], "symbols": ["brackets", "operators", "delimiters"]},
        },
        # Complexity 3
        {
            "complexity": 3,
            "content": "public String greet(String name) {\n    return \"Hello, \" + name;\n}",
            "tags": {"constructs": ["method"], "symbols": ["brackets", "quotes", "delimiters"]},
        },
        {
            "complexity": 3,
            "content": "List<Integer> numbers = Arrays.asList(1, 2, 3, 4, 5);\nnumbers.stream().map(n -> n * n).collect(Collectors.toList());",
            "tags": {"constructs": ["stream", "lambda"], "symbols": ["brackets", "operators", "special"]},
        },
        # Complexity 4
        {
            "complexity": 4,
            "content": "public int factorial(int n) {\n    if (n <= 1) return 1;\n    return n * factorial(n - 1);\n}",
            "tags": {"constructs": ["method", "recursion"], "symbols": ["brackets", "operators", "delimiters"]},
        },
        {
            "complexity": 4,
            "content": "Map<String, Integer> map = new HashMap<>();\nmap.put(\"a\", 1);\nmap.put(\"b\", 2);",
            "tags": {"constructs": ["generics", "map"], "symbols": ["brackets", "delimiters", "special"]},
        },
        # Complexity 5
        {
            "complexity": 5,
            "content": "public class Person {\n    private String name;\n    \n    public Person(String name) {\n        this.name = name;\n    }\n    \n    public String greet() {\n        return \"Hi, \" + this.name;\n    }\n}",
            "tags": {"constructs": ["class", "constructor"], "symbols": ["brackets", "delimiters"]},
        },
        {
            "complexity": 5,
            "content": "try {\n    int result = 10 / 0;\n} catch (ArithmeticException e) {\n    System.err.println(\"Error: \" + e.getMessage());\n}",
            "tags": {"constructs": ["exception"], "symbols": ["brackets", "delimiters"]},
        },
        # Complexity 6
        {
            "complexity": 6,
            "content": "public interface Comparable<T> {\n    int compareTo(T other);\n}\n\npublic class Box<T> implements Comparable<Box<T>> {\n    private T value;\n    \n    public int compareTo(Box<T> other) {\n        return 0;\n    }\n}",
            "tags": {"constructs": ["interface", "generics"], "symbols": ["brackets", "special"]},
        },
        {
            "complexity": 6,
            "content": "numbers.stream()\n    .filter(n -> n > 0)\n    .map(n -> n * 2)\n    .reduce(0, Integer::sum);",
            "tags": {"constructs": ["stream", "method_reference"], "symbols": ["brackets", "operators", "special"]},
        },
        # Complexity 7
        {
            "complexity": 7,
            "content": "@Override\npublic boolean equals(Object obj) {\n    if (this == obj) return true;\n    if (obj == null || getClass() != obj.getClass()) return false;\n    Person person = (Person) obj;\n    return Objects.equals(name, person.name);\n}",
            "tags": {"constructs": ["annotation", "override"], "symbols": ["brackets", "operators", "special"]},
        },
        {
            "complexity": 7,
            "content": "public <T extends Comparable<T>> T max(List<T> list) {\n    return list.stream()\n        .max(Comparable::compareTo)\n        .orElseThrow(NoSuchElementException::new);\n}",
            "tags": {"constructs": ["generics", "stream"], "symbols": ["brackets", "special"]},
        },
        # Complexity 8
        {
            "complexity": 8,
            "content": "public class Builder {\n    private String field1;\n    private int field2;\n    \n    public Builder setField1(String value) {\n        this.field1 = value;\n        return this;\n    }\n    \n    public Builder setField2(int value) {\n        this.field2 = value;\n        return this;\n    }\n    \n    public Object build() {\n        return new Object();\n    }\n}",
            "tags": {"constructs": ["builder_pattern"], "symbols": ["brackets", "delimiters"]},
        },
    ],
    "cpp": [
        # Complexity 1
        {
            "complexity": 1,
            "content": "int x = 5;\nint y = 10;",
            "tags": {"constructs": ["variable"], "symbols": ["delimiters"]},
        },
        {
            "complexity": 1,
            "content": "std::string name = \"Alice\";\nint age = 25;",
            "tags": {"constructs": ["variable", "string"], "symbols": ["quotes", "delimiters", "special"]},
        },
        # Complexity 2
        {
            "complexity": 2,
            "content": "if (x > 5) {\n    std::cout << x << std::endl;\n}",
            "tags": {"constructs": ["conditional"], "symbols": ["brackets", "operators", "special"]},
        },
        {
            "complexity": 2,
            "content": "for (int i = 0; i < 10; i++) {\n    std::cout << i << std::endl;\n}",
            "tags": {"constructs": ["loop"], "symbols": ["brackets", "operators", "delimiters"]},
        },
        # Complexity 3
        {
            "complexity": 3,
            "content": "std::string greet(const std::string& name) {\n    return \"Hello, \" + name;\n}",
            "tags": {"constructs": ["function", "reference"], "symbols": ["brackets", "operators", "special"]},
        },
        {
            "complexity": 3,
            "content": "std::vector<int> numbers = {1, 2, 3, 4, 5};\nfor (const auto& n : numbers) {\n    std::cout << n << std::endl;\n}",
            "tags": {"constructs": ["range_for", "auto"], "symbols": ["brackets", "special"]},
        },
        # Complexity 4
        {
            "complexity": 4,
            "content": "int factorial(int n) {\n    if (n <= 1) return 1;\n    return n * factorial(n - 1);\n}",
            "tags": {"constructs": ["function", "recursion"], "symbols": ["brackets", "operators", "delimiters"]},
        },
        {
            "complexity": 4,
            "content": "std::map<std::string, int> map;\nmap[\"a\"] = 1;\nmap[\"b\"] = 2;",
            "tags": {"constructs": ["map"], "symbols": ["brackets", "delimiters", "special"]},
        },
        # Complexity 5
        {
            "complexity": 5,
            "content": "class Person {\nprivate:\n    std::string name;\n    \npublic:\n    Person(const std::string& n) : name(n) {}\n    \n    std::string greet() const {\n        return \"Hi, \" + name;\n    }\n};",
            "tags": {"constructs": ["class", "constructor", "initializer_list"], "symbols": ["brackets", "special"]},
        },
        {
            "complexity": 5,
            "content": "try {\n    throw std::runtime_error(\"Error occurred\");\n} catch (const std::exception& e) {\n    std::cerr << \"Error: \" << e.what() << std::endl;\n}",
            "tags": {"constructs": ["exception"], "symbols": ["brackets", "operators", "special"]},
        },
        # Complexity 6
        {
            "complexity": 6,
            "content": "template<typename T>\nclass Box {\nprivate:\n    T value;\n    \npublic:\n    Box(T v) : value(v) {}\n    T getValue() const { return value; }\n};",
            "tags": {"constructs": ["template", "class"], "symbols": ["brackets", "special"]},
        },
        {
            "complexity": 6,
            "content": "auto lambda = [](int a, int b) -> int {\n    return a + b;\n};\nint result = lambda(5, 3);",
            "tags": {"constructs": ["lambda", "auto"], "symbols": ["brackets", "operators", "special"]},
        },
        # Complexity 7
        {
            "complexity": 7,
            "content": "template<typename T>\nT max(const std::vector<T>& vec) {\n    return *std::max_element(vec.begin(), vec.end());\n}",
            "tags": {"constructs": ["template", "iterator"], "symbols": ["brackets", "operators", "special"]},
        },
        {
            "complexity": 7,
            "content": "std::shared_ptr<Object> ptr = std::make_shared<Object>();\nstd::weak_ptr<Object> weak = ptr;",
            "tags": {"constructs": ["smart_pointer"], "symbols": ["brackets", "operators", "special"]},
        },
        # Complexity 8
        {
            "complexity": 8,
            "content": "template<typename... Args>\nvoid print(Args... args) {\n    (std::cout << ... << args) << std::endl;\n}",
            "tags": {"constructs": ["variadic_template", "fold_expression"], "symbols": ["brackets", "operators", "special"]},
        },
        {
            "complexity": 8,
            "content": "class Singleton {\nprivate:\n    Singleton() {}\n    static Singleton* instance;\n    \npublic:\n    static Singleton* getInstance() {\n        if (!instance) {\n            instance = new Singleton();\n        }\n        return instance;\n    }\n};",
            "tags": {"constructs": ["singleton_pattern"], "symbols": ["brackets", "operators", "special"]},
        },
    ],
    "typescript": [
        # Complexity 1
        {
            "complexity": 1,
            "content": "let x: number = 5;\nlet y: number = 10;",
            "tags": {"constructs": ["variable", "type"], "symbols": ["delimiters"]},
        },
        {
            "complexity": 1,
            "content": "const name: string = 'Alice';\nconst age: number = 25;",
            "tags": {
                "constructs": ["const", "type"],
                "symbols": ["quotes", "delimiters"],
            },
        },
        # Complexity 3
        {
            "complexity": 3,
            "content": "function greet(name: string): string {\n  return `Hello, ${name}`;\n}",
            "tags": {
                "constructs": ["function", "type"],
                "symbols": ["brackets", "delimiters"],
            },
        },
        {
            "complexity": 3,
            "content": "interface User {\n  name: string;\n  age: number;\n}",
            "tags": {
                "constructs": ["interface"],
                "symbols": ["brackets", "delimiters"],
            },
        },
        # Complexity 5
        {
            "complexity": 5,
            "content": "type Result<T> = { success: true; data: T } | { success: false; error: string };",
            "tags": {
                "constructs": ["type_alias", "generic", "union"],
                "symbols": ["brackets", "operators", "special"],
            },
        },
        {
            "complexity": 5,
            "content": "class Container<T> {\n  constructor(private value: T) {}\n  \n  map<U>(fn: (val: T) => U): Container<U> {\n    return new Container(fn(this.value));\n  }\n}",
            "tags": {
                "constructs": ["class", "generic"],
                "symbols": ["brackets", "special"],
            },
        },
        # Complexity 7
        {
            "complexity": 7,
            "content": "function pickKeys<T, K extends keyof T>(obj: T, keys: K[]): Pick<T, K> {\n  return keys.reduce((acc, key) => {\n    acc[key] = obj[key];\n    return acc;\n  }, {} as Pick<T, K>);\n}",
            "tags": {
                "constructs": ["generic", "utility_type"],
                "symbols": ["brackets", "operators", "special"],
            },
        },
        # Complexity 9
        {
            "complexity": 9,
            "content": "type DeepPartial<T> = {\n  [P in keyof T]?: T[P] extends object ? DeepPartial<T[P]> : T[P];\n};",
            "tags": {
                "constructs": ["mapped_type", "conditional", "recursive"],
                "symbols": ["brackets", "operators", "special"],
            },
        },
    ],
    "go": [
        # Complexity 1
        {
            "complexity": 1,
            "content": "x := 5\ny := 10",
            "tags": {"constructs": ["variable"], "symbols": ["operators"]},
        },
        # Complexity 2
        {
            "complexity": 2,
            "content": "if x > 5 {\n\tfmt.Println(x)\n}",
            "tags": {
                "constructs": ["conditional"],
                "symbols": ["brackets", "operators"],
            },
        },
        {
            "complexity": 2,
            "content": "for i := 0; i < 10; i++ {\n\tfmt.Println(i)\n}",
            "tags": {
                "constructs": ["loop"],
                "symbols": ["brackets", "operators", "delimiters"],
            },
        },
        # Complexity 3
        {
            "complexity": 3,
            "content": 'func greet(name string) string {\n\treturn fmt.Sprintf("Hello, %s", name)\n}',
            "tags": {
                "constructs": ["function"],
                "symbols": ["brackets", "delimiters", "quotes"],
            },
        },
        {
            "complexity": 3,
            "content": "numbers := []int{1, 2, 3, 4, 5}\nfor _, num := range numbers {\n\tfmt.Println(num)\n}",
            "tags": {
                "constructs": ["slice", "range"],
                "symbols": ["brackets", "operators"],
            },
        },
        # Complexity 4
        {
            "complexity": 4,
            "content": "func factorial(n int) int {\n\tif n <= 1 {\n\t\treturn 1\n\t}\n\treturn n * factorial(n-1)\n}",
            "tags": {
                "constructs": ["function", "recursion"],
                "symbols": ["brackets", "operators"],
            },
        },
        # Complexity 5
        {
            "complexity": 5,
            "content": 'type Person struct {\n\tName string\n\tAge  int\n}\n\nfunc (p Person) Greet() string {\n\treturn fmt.Sprintf("Hi, %s", p.Name)\n}',
            "tags": {
                "constructs": ["struct", "method"],
                "symbols": ["brackets", "delimiters"],
            },
        },
        {
            "complexity": 5,
            "content": 'func divide(a, b float64) (float64, error) {\n\tif b == 0 {\n\t\treturn 0, errors.New("division by zero")\n\t}\n\treturn a / b, nil\n}',
            "tags": {
                "constructs": ["function", "error"],
                "symbols": ["brackets", "operators"],
            },
        },
        # Complexity 6
        {
            "complexity": 6,
            "content": "func worker(id int, jobs <-chan int, results chan<- int) {\n\tfor job := range jobs {\n\t\tresults <- job * 2\n\t}\n}",
            "tags": {
                "constructs": ["goroutine", "channel"],
                "symbols": ["brackets", "operators", "special"],
            },
        },
        # Complexity 7
        {
            "complexity": 7,
            "content": "type Reader interface {\n\tRead(p []byte) (n int, err error)\n}\n\ntype Writer interface {\n\tWrite(p []byte) (n int, err error)\n}\n\ntype ReadWriter interface {\n\tReader\n\tWriter\n}",
            "tags": {
                "constructs": ["interface", "composition"],
                "symbols": ["brackets", "delimiters"],
            },
        },
        # Complexity 8
        {
            "complexity": 8,
            "content": "func Map[T, U any](slice []T, fn func(T) U) []U {\n\tresult := make([]U, len(slice))\n\tfor i, v := range slice {\n\t\tresult[i] = fn(v)\n\t}\n\treturn result\n}",
            "tags": {
                "constructs": ["generic", "higher_order"],
                "symbols": ["brackets", "operators", "special"],
            },
        },
    ],
    "rust": [
        # Complexity 1
        {
            "complexity": 1,
            "content": "let x = 5;\nlet y = 10;",
            "tags": {"constructs": ["variable"], "symbols": ["delimiters"]},
        },
        {
            "complexity": 1,
            "content": "let mut count = 0;\ncount += 1;",
            "tags": {"constructs": ["mutable"], "symbols": ["operators", "delimiters"]},
        },
        # Complexity 2
        {
            "complexity": 2,
            "content": 'if x > 5 {\n    println!("{}", x);\n}',
            "tags": {
                "constructs": ["conditional", "macro"],
                "symbols": ["brackets", "operators", "special"],
            },
        },
        {
            "complexity": 2,
            "content": 'for i in 0..10 {\n    println!("{}", i);\n}',
            "tags": {
                "constructs": ["loop", "range"],
                "symbols": ["brackets", "operators"],
            },
        },
        # Complexity 3
        {
            "complexity": 3,
            "content": 'fn greet(name: &str) -> String {\n    format!("Hello, {}", name)\n}',
            "tags": {
                "constructs": ["function", "reference"],
                "symbols": ["brackets", "special"],
            },
        },
        {
            "complexity": 3,
            "content": "let numbers = vec![1, 2, 3, 4, 5];\nlet squares: Vec<_> = numbers.iter().map(|x| x * x).collect();",
            "tags": {
                "constructs": ["vector", "iterator", "closure"],
                "symbols": ["brackets", "operators", "special"],
            },
        },
        # Complexity 4
        {
            "complexity": 4,
            "content": "fn factorial(n: u32) -> u32 {\n    if n <= 1 {\n        1\n    } else {\n        n * factorial(n - 1)\n    }\n}",
            "tags": {
                "constructs": ["function", "recursion"],
                "symbols": ["brackets", "operators"],
            },
        },
        {
            "complexity": 4,
            "content": 'match result {\n    Ok(value) => println!("Success: {}", value),\n    Err(e) => eprintln!("Error: {}", e),\n}',
            "tags": {
                "constructs": ["match", "result"],
                "symbols": ["brackets", "special"],
            },
        },
        # Complexity 5
        {
            "complexity": 5,
            "content": 'struct Person {\n    name: String,\n    age: u32,\n}\n\nimpl Person {\n    fn greet(&self) -> String {\n        format!("Hi, {}", self.name)\n    }\n}',
            "tags": {
                "constructs": ["struct", "impl"],
                "symbols": ["brackets", "special"],
            },
        },
        {
            "complexity": 5,
            "content": 'fn divide(a: f64, b: f64) -> Result<f64, String> {\n    if b == 0.0 {\n        Err("Division by zero".to_string())\n    } else {\n        Ok(a / b)\n    }\n}',
            "tags": {
                "constructs": ["function", "result"],
                "symbols": ["brackets", "operators"],
            },
        },
        # Complexity 6
        {
            "complexity": 6,
            "content": 'trait Drawable {\n    fn draw(&self);\n}\n\nimpl Drawable for Circle {\n    fn draw(&self) {\n        println!("Drawing circle");\n    }\n}',
            "tags": {
                "constructs": ["trait", "impl"],
                "symbols": ["brackets", "special"],
            },
        },
        # Complexity 7
        {
            "complexity": 7,
            "content": "fn longest<'a>(x: &'a str, y: &'a str) -> &'a str {\n    if x.len() > y.len() {\n        x\n    } else {\n        y\n    }\n}",
            "tags": {
                "constructs": ["lifetime", "generic"],
                "symbols": ["brackets", "operators", "special"],
            },
        },
        # Complexity 8
        {
            "complexity": 8,
            "content": "use std::sync::{Arc, Mutex};\nuse std::thread;\n\nlet counter = Arc::new(Mutex::new(0));\nlet mut handles = vec![];\n\nfor _ in 0..10 {\n    let counter = Arc::clone(&counter);\n    let handle = thread::spawn(move || {\n        let mut num = counter.lock().unwrap();\n        *num += 1;\n    });\n    handles.push(handle);\n}",
            "tags": {
                "constructs": ["concurrency", "arc", "mutex"],
                "symbols": ["brackets", "operators", "special"],
            },
        },
    ],
}


def calculate_snippet_metadata(content: str) -> dict:
    """Calculate metadata for a snippet."""
    lines = content.split("\n")
    char_count = len(content)
    line_count = len(lines)

    # Calculate symbol density (non-alphanumeric, non-whitespace chars)
    symbol_chars = sum(1 for c in content if not c.isalnum() and not c.isspace())
    symbol_density = symbol_chars / char_count if char_count > 0 else 0

    # Calculate max nesting depth (indentation level)
    max_indent = 0
    for line in lines:
        if line.strip():
            indent = len(line) - len(line.lstrip())
            # Assume 2 or 4 spaces per level, or 1 tab
            if "\t" in line:
                level = indent
            else:
                level = indent // 4 if indent >= 4 else indent // 2
            max_indent = max(max_indent, level)

    return {
        "char_count": char_count,
        "line_count": line_count,
        "symbol_density": round(symbol_density, 3),
        "nesting_depth": max_indent,
    }
