# 🔢 Simple Calculator

A command-line calculator built with **Claude Code** and **NVIDIA NIM** (free tier).

## 🚀 Quick Start

```bash
# Run a calculation
python main.py 10 + 5

# Output: 10.0 + 5.0 = 15.0
```

## 📋 Requirements

- Python 3.7+
- No external dependencies for runtime

## 🧪 Testing

```bash
# Install pytest
pip install pytest

# Run tests
python -m pytest test_calculator.py -v
```

## 💡 Usage

```bash
python main.py <number1> <operation> <number2>
```

### Supported Operations

| Operation | Symbol | Example |
|-----------|--------|---------|
| Addition | `+` | `10 + 5` |
| Subtraction | `-` | `10 - 5` |
| Multiplication | `*` or `x` | `10 * 5` |
| Division | `/` | `10 / 2` |

### Examples

```bash
# Addition
python main.py 42 + 8

# Subtraction
python main.py 100 - 25

# Multiplication
python main.py 7 * 6

# Division
python main.py 20 / 4
```

## 🛠️ Development

This project was generated using:
- **Claude Code** (v2.1.42)
- **NVIDIA NIM** (free API tier)
- Model: `moonshotai/kimi-k2-thinking`

## 📄 License

MIT - Feel free to use and modify!
