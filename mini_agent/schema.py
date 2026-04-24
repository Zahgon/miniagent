"""
核心数据结构定义
"""
from enum import Enum
from typing import List, Optional, Dict, Any
from pydantic import BaseModel


class Role(str, Enum):
    SYSTEM = "system"
    USER = "user"
    ASSISTANT = "assistant"
    TOOL = "tool"


class AgentState(str, Enum):
    IDLE = "idle"
    RUNNING = "running"
    FINISHED = "finished"


class Message(BaseModel):
    role: Role
    content: Optional[str] = None
    tool_calls: Optional[List[Dict[str, Any]]] = None
    tool_call_id: Optional[str] = None
    
    @classmethod
    def user_message(cls, content: str) -> "Message":
        pass
    
    @classmethod
    def assistant_message(cls, content: str, tool_calls: Optional[List[Dict]] = None) -> "Message":
        pass
    
    @classmethod
    def tool_message(cls, content: str, tool_call_id: str) -> "Message":
        pass


class Memory(BaseModel):
    messages: List[Message] = []
    
    def add_message(self, message: Message):
        pass
    
    def get_messages(self) -> List[Dict[str, Any]]:
        """转换为OpenAI API格式"""
        pass
