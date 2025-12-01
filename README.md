# Python Foundations

A comprehensive learning repository for Python fundamentals including data types, data structures, object-oriented programming, and data manipulation libraries.

## Repository Structure

```
python-foundations/
├── notebooks/               # Jupyter notebooks for tutorials
│   ├── 01_data_types.ipynb        # Data types and type conversion
│   ├── 02_data_structures.ipynb   # Lists, tuples, dicts, sets
│   ├── 03_oop_basics.ipynb        # Classes, inheritance, polymorphism
│   └── 04_numpy_pandas.ipynb      # NumPy arrays and Pandas DataFrames
│
├── src/                    # Source code modules
│   ├── utils/
│   │   └── io_tools.py            # File I/O utilities
│   ├── oop/
│   │   └── bank_account.py        # OOP example with inheritance
│   └── algorithms/
│       ├── stack.py               # Stack data structure
│       └── queue.py               # Queue data structure
│
├── projects/               # Real-world projects
│   ├── password_generator/        # Password generation tool
│   └── log_analyzer/              # Log file analysis tool
│
├── tests/                  # Unit tests
├── requirements.txt        # Project dependencies
└── README.md              # This file
```

## Installation

1. Clone the repository:
```bash
git clone https://github.com/yourusername/python-foundations.git
cd python-foundations
```

2. Install dependencies:
```bash
pip install -r requirements.txt
```

## Contents

### Notebooks
- **01_data_types.ipynb**: Learn about Python's fundamental data types
- **02_data_structures.ipynb**: Master lists, tuples, dictionaries, and sets
- **03_oop_basics.ipynb**: Understand classes, inheritance, and polymorphism
- **04_numpy_pandas.ipynb**: Work with numerical and tabular data

### Source Modules
- **io_tools.py**: Utilities for reading and writing files
- **bank_account.py**: Example of OOP with BankAccount and SavingsAccount classes
- **stack.py**: Last In First Out (LIFO) data structure
- **queue.py**: First In First Out (FIFO) data structure

### Projects
- **password_generator**: Generate secure passwords with custom parameters
- **log_analyzer**: Parse and analyze log files

## Usage

Run Jupyter notebooks:
```bash
jupyter notebook notebooks/
```

Run source modules:
```bash
python -m src.algorithms.stack
python -m src.algorithms.queue
```

Run tests:
```bash
pytest tests/
```

## Learning Path

1. Start with notebooks for theoretical understanding
2. Explore source code examples in `src/`
3. Work through the projects to apply concepts
4. Write tests to validate your understanding

## Contributing

Feel free to add more examples, projects, or improve existing code.

## License

This project is open source and available under the MIT License.
