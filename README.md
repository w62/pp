[Based on here](https://bishrulhaq.com/posts/modern-python-314-setup-for-llm-projects-uv-virtualenvs-typing-and-project-layout)


```python
uv init pp --python 3.14
cd pp
uv add httpx pydantic
uv add --dev ruff mypy pytest
uv run python -V
uv run main.py
```
