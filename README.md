# AI Agent Framework

A versatile Python framework for building AI agents that can solve various use cases through modular, extensible architecture.

## Features

- **Modular Architecture**: Easy to extend with custom use cases
- **Task Management**: Add, track, and manage multiple tasks
- **Built-in Use Cases**: Text analysis, data processing, and web scraping
- **Logging**: Comprehensive logging for debugging and monitoring
- **Status Tracking**: Real-time agent and task status monitoring

## Installation

1. Clone or download the project
2. Install dependencies:
```bash
pip install -r requirements.txt
```

## Quick Start

```python
from ai_agent import AIAgent

# Create an agent
agent = AIAgent("My Agent")

# Add a task
task_id = agent.add_task("Analyze text sentiment")

# Execute the task
context = {
    "text": "This is amazing!",
    "analysis_type": "sentiment"
}
result = agent.execute_task(task_id, "text_analysis", context)
print(result)
```

## Built-in Use Cases

### 1. Text Analysis (`text_analysis`)
Analyzes and processes text data with support for:
- Basic statistics (word count, character count)
- Sentiment analysis (simple positive/negative detection)

**Context parameters:**
- `text` (str): Text to analyze
- `analysis_type` (str): "basic" or "sentiment"

### 2. Data Processing (`data_processing`)
Processes and transforms structured data with support for:
- Filtering data based on key-value pairs
- Transforming data (uppercase, lowercase, reverse)

**Context parameters:**
- `data` (list): List of dictionaries to process
- `operation` (str): "filter" or "transform"
- `filter_key`/`filter_value`: For filtering
- `transform_key`/`transform_function`: For transformation

### 3. Web Scraping (`web_scraping`)
Extracts basic information from websites:
- HTTP status and headers
- Page title extraction
- Link counting

**Context parameters:**
- `url` (str): URL to scrape

## Creating Custom Use Cases

Create your own use cases by extending the `UseCase` abstract class:

```python
from ai_agent import UseCase, Task

class CustomUseCase(UseCase):
    def get_name(self) -> str:
        return "custom_use_case"
    
    def get_description(self) -> str:
        return "Description of your use case"
    
    def execute(self, task: Task, context: dict) -> dict:
        # Your implementation here
        return {"result": "success"}

# Register with agent
agent.register_use_case(CustomUseCase())
```

## API Reference

### AIAgent Class

#### Methods:
- `add_task(description, priority=1)`: Add a new task
- `execute_task(task_id, use_case_name, context)`: Execute a task
- `get_available_use_cases()`: Get list of available use cases
- `get_task_status(task_id)`: Get status of a specific task
- `get_all_tasks()`: Get all tasks and their status
- `get_results(task_id)`: Get results of a completed task
- `register_use_case(use_case)`: Register a new use case

### Task Management

Tasks have the following properties:
- `id`: Unique identifier
- `description`: Task description
- `priority`: Priority level (1-10)
- `status`: Current status (pending, completed, error)
- `created_at`: Creation timestamp
- `completed_at`: Completion timestamp

## Running the Demo

Execute the main script to see a demonstration:

```bash
python ai_agent.py
```

This will run examples of all built-in use cases and show the agent in action.

## Agent Status

The agent can be in one of these states:
- `IDLE`: Not currently processing
- `THINKING`: Planning task execution
- `ACTING`: Executing a task
- `COMPLETED`: Task completed successfully
- `ERROR`: Task failed with an error

## Logging

The agent includes comprehensive logging that outputs:
- Task creation and completion
- Use case registration
- Errors and warnings
- Status changes

## Example Use Cases

### Customer Service Bot
```python
agent.add_task("Analyze customer feedback")
context = {
    "text": "The product quality is excellent but shipping was slow",
    "analysis_type": "sentiment"
}
result = agent.execute_task(task_id, "text_analysis", context)
```

### Data Pipeline
```python
agent.add_task("Process user registrations")
context = {
    "data": user_data,
    "operation": "filter",
    "filter_key": "status",
    "filter_value": "active"
}
result = agent.execute_task(task_id, "data_processing", context)
```

### Content Monitoring
```python
agent.add_task("Monitor website changes")
context = {"url": "https://example.com"}
result = agent.execute_task(task_id, "web_scraping", context)
```

## Extending the Framework

The framework is designed to be easily extensible:

1. **New Use Cases**: Create classes extending `UseCase`
2. **Custom Data Types**: Add support for new data formats
3. **Integration**: Connect to external APIs and services
4. **Persistence**: Add database storage for tasks and results
5. **Scheduling**: Add task scheduling capabilities

## License

This project is open source and available under the MIT License.
