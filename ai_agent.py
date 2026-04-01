#!/usr/bin/env python3
"""
AI Agent Script - A versatile AI agent framework for solving various use cases
"""

import json
import logging
import sys
import time
from abc import ABC, abstractmethod
from dataclasses import dataclass
from enum import Enum
from typing import Dict, List, Optional, Any
import requests
from datetime import datetime


class AgentStatus(Enum):
    IDLE = "idle"
    THINKING = "thinking"
    ACTING = "acting"
    COMPLETED = "completed"
    ERROR = "error"


@dataclass
class Task:
    id: str
    description: str
    priority: int = 1
    status: str = "pending"
    created_at: datetime = None
    completed_at: Optional[datetime] = None
    
    def __post_init__(self):
        if self.created_at is None:
            self.created_at = datetime.now()


class UseCase(ABC):
    """Abstract base class for different use cases"""
    
    @abstractmethod
    def get_name(self) -> str:
        pass
    
    @abstractmethod
    def get_description(self) -> str:
        pass
    
    @abstractmethod
    def execute(self, task: Task, context: Dict[str, Any]) -> Dict[str, Any]:
        pass


class TextAnalysisUseCase(UseCase):
    """Use case for text analysis and processing"""
    
    def get_name(self) -> str:
        return "text_analysis"
    
    def get_description(self) -> str:
        return "Analyze and process text data"
    
    def execute(self, task: Task, context: Dict[str, Any]) -> Dict[str, Any]:
        text = context.get("text", "")
        analysis_type = context.get("analysis_type", "basic")
        
        result = {
            "task_id": task.id,
            "analysis_type": analysis_type,
            "text_length": len(text),
            "word_count": len(text.split()),
            "character_count": len(text.replace(" ", "")),
            "timestamp": datetime.now().isoformat()
        }
        
        if analysis_type == "sentiment":
            # Simple sentiment analysis (placeholder)
            positive_words = ["good", "great", "excellent", "amazing", "wonderful"]
            negative_words = ["bad", "terrible", "awful", "horrible", "poor"]
            
            words = text.lower().split()
            positive_count = sum(1 for word in words if word in positive_words)
            negative_count = sum(1 for word in words if word in negative_words)
            
            if positive_count > negative_count:
                sentiment = "positive"
            elif negative_count > positive_count:
                sentiment = "negative"
            else:
                sentiment = "neutral"
            
            result["sentiment"] = sentiment
            result["positive_words"] = positive_count
            result["negative_words"] = negative_count
        
        return result


class DataProcessingUseCase(UseCase):
    """Use case for data processing and transformation"""
    
    def get_name(self) -> str:
        return "data_processing"
    
    def get_description(self) -> str:
        return "Process and transform data"
    
    def execute(self, task: Task, context: Dict[str, Any]) -> Dict[str, Any]:
        data = context.get("data", [])
        operation = context.get("operation", "filter")
        
        result = {
            "task_id": task.id,
            "operation": operation,
            "input_count": len(data),
            "timestamp": datetime.now().isoformat()
        }
        
        if operation == "filter":
            filter_key = context.get("filter_key", "")
            filter_value = context.get("filter_value", "")
            filtered_data = [item for item in data if str(item.get(filter_key, "")) == str(filter_value)]
            result["filtered_data"] = filtered_data
            result["output_count"] = len(filtered_data)
        
        elif operation == "transform":
            transform_key = context.get("transform_key", "")
            transform_func = context.get("transform_function", "upper")
            
            transformed_data = []
            for item in data:
                new_item = item.copy()
                if transform_key in item:
                    if transform_func == "upper":
                        new_item[transform_key] = str(item[transform_key]).upper()
                    elif transform_func == "lower":
                        new_item[transform_key] = str(item[transform_key]).lower()
                    elif transform_func == "reverse":
                        new_item[transform_key] = str(item[transform_key])[::-1]
                transformed_data.append(new_item)
            
            result["transformed_data"] = transformed_data
            result["output_count"] = len(transformed_data)
        
        return result


class WebScrapingUseCase(UseCase):
    """Use case for web scraping and data extraction"""
    
    def get_name(self) -> str:
        return "web_scraping"
    
    def get_description(self) -> str:
        return "Extract data from websites"
    
    def execute(self, task: Task, context: Dict[str, Any]) -> Dict[str, Any]:
        url = context.get("url", "")
        
        try:
            response = requests.get(url, timeout=10)
            response.raise_for_status()
            
            result = {
                "task_id": task.id,
                "url": url,
                "status_code": response.status_code,
                "content_length": len(response.text),
                "headers": dict(response.headers),
                "timestamp": datetime.now().isoformat(),
                "success": True
            }
            
            # Extract basic information
            content = response.text
            title_start = content.find("<title>")
            title_end = content.find("</title>")
            
            if title_start != -1 and title_end != -1:
                title = content[title_start + 7:title_end]
                result["title"] = title
            
            # Count links
            link_count = content.count("<a href=")
            result["link_count"] = link_count
            
        except Exception as e:
            result = {
                "task_id": task.id,
                "url": url,
                "error": str(e),
                "timestamp": datetime.now().isoformat(),
                "success": False
            }
        
        return result


class AIAgent:
    """Main AI Agent class that manages tasks and use cases"""
    
    def __init__(self, name: str = "AI Agent"):
        self.name = name
        self.status = AgentStatus.IDLE
        self.tasks: List[Task] = []
        self.use_cases: Dict[str, UseCase] = {}
        self.results: Dict[str, Any] = {}
        self.logger = self._setup_logger()
        
        # Register default use cases
        self._register_default_use_cases()
    
    def _setup_logger(self) -> logging.Logger:
        """Setup logging configuration"""
        logger = logging.getLogger(self.name)
        logger.setLevel(logging.INFO)
        
        if not logger.handlers:
            handler = logging.StreamHandler(sys.stdout)
            formatter = logging.Formatter(
                '%(asctime)s - %(name)s - %(levelname)s - %(message)s'
            )
            handler.setFormatter(formatter)
            logger.addHandler(handler)
        
        return logger
    
    def _register_default_use_cases(self):
        """Register default use cases"""
        self.register_use_case(TextAnalysisUseCase())
        self.register_use_case(DataProcessingUseCase())
        self.register_use_case(WebScrapingUseCase())
    
    def register_use_case(self, use_case: UseCase):
        """Register a new use case"""
        self.use_cases[use_case.get_name()] = use_case
        self.logger.info(f"Registered use case: {use_case.get_name()}")
    
    def add_task(self, description: str, priority: int = 1) -> str:
        """Add a new task to the agent"""
        task_id = f"task_{len(self.tasks) + 1}"
        task = Task(id=task_id, description=description, priority=priority)
        self.tasks.append(task)
        self.logger.info(f"Added task: {task_id} - {description}")
        return task_id
    
    def get_available_use_cases(self) -> List[Dict[str, str]]:
        """Get list of available use cases"""
        return [
            {
                "name": name,
                "description": use_case.get_description()
            }
            for name, use_case in self.use_cases.items()
        ]
    
    def execute_task(self, task_id: str, use_case_name: str, context: Dict[str, Any]) -> Dict[str, Any]:
        """Execute a specific task with a given use case"""
        self.status = AgentStatus.THINKING
        
        # Find the task
        task = next((t for t in self.tasks if t.id == task_id), None)
        if not task:
            self.status = AgentStatus.ERROR
            raise ValueError(f"Task {task_id} not found")
        
        # Find the use case
        use_case = self.use_cases.get(use_case_name)
        if not use_case:
            self.status = AgentStatus.ERROR
            raise ValueError(f"Use case {use_case_name} not found")
        
        try:
            self.status = AgentStatus.ACTING
            self.logger.info(f"Executing task {task_id} with use case {use_case_name}")
            
            result = use_case.execute(task, context)
            
            task.status = "completed"
            task.completed_at = datetime.now()
            self.results[task_id] = result
            
            self.status = AgentStatus.COMPLETED
            self.logger.info(f"Task {task_id} completed successfully")
            
            return result
            
        except Exception as e:
            task.status = "error"
            self.status = AgentStatus.ERROR
            self.logger.error(f"Task {task_id} failed: {str(e)}")
            raise
    
    def get_task_status(self, task_id: str) -> Optional[Dict[str, Any]]:
        """Get the status of a specific task"""
        task = next((t for t in self.tasks if t.id == task_id), None)
        if not task:
            return None
        
        return {
            "id": task.id,
            "description": task.description,
            "status": task.status,
            "priority": task.priority,
            "created_at": task.created_at.isoformat(),
            "completed_at": task.completed_at.isoformat() if task.completed_at else None
        }
    
    def get_all_tasks(self) -> List[Dict[str, Any]]:
        """Get all tasks and their status"""
        return [self.get_task_status(task.id) for task in self.tasks]
    
    def get_results(self, task_id: str) -> Optional[Dict[str, Any]]:
        """Get the results of a completed task"""
        return self.results.get(task_id)


def main():
    """Main function to demonstrate the AI agent"""
    print("🤖 AI Agent Framework")
    print("=" * 50)
    
    # Create an AI agent
    agent = AIAgent("Demo Agent")
    
    # Show available use cases
    print("\n📋 Available Use Cases:")
    for uc in agent.get_available_use_cases():
        print(f"  • {uc['name']}: {uc['description']}")
    
    # Example 1: Text Analysis
    print("\n📝 Example 1: Text Analysis")
    task1_id = agent.add_task("Analyze customer feedback", priority=1)
    context1 = {
        "text": "This product is amazing! I love the quality and design.",
        "analysis_type": "sentiment"
    }
    
    result1 = agent.execute_task(task1_id, "text_analysis", context1)
    print(f"Result: {json.dumps(result1, indent=2)}")
    
    # Example 2: Data Processing
    print("\n🔧 Example 2: Data Processing")
    task2_id = agent.add_task("Process user data", priority=2)
    context2 = {
        "data": [
            {"name": "Alice", "age": 30, "city": "New York"},
            {"name": "Bob", "age": 25, "city": "Los Angeles"},
            {"name": "Charlie", "age": 35, "city": "New York"}
        ],
        "operation": "filter",
        "filter_key": "city",
        "filter_value": "New York"
    }
    
    result2 = agent.execute_task(task2_id, "data_processing", context2)
    print(f"Result: {json.dumps(result2, indent=2)}")
    
    # Example 3: Web Scraping
    print("\n🌐 Example 3: Web Scraping")
    task3_id = agent.add_task("Scrape website information", priority=3)
    context3 = {
        "url": "https://httpbin.org/html"
    }
    
    result3 = agent.execute_task(task3_id, "web_scraping", context3)
    print(f"Result: {json.dumps(result3, indent=2)}")
    
    # Show all tasks
    print("\n📊 All Tasks:")
    for task in agent.get_all_tasks():
        print(f"  • {task['id']}: {task['description']} ({task['status']})")
    
    print(f"\n✅ Agent Status: {agent.status.value}")


if __name__ == "__main__":
    main()
