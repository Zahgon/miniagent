"""
LLM接口实现
"""
from typing import List, Dict, Any, Optional
from openai import AsyncOpenAI
from pydantic import BaseModel


class LLMResponse(BaseModel):
    """LLM响应结果"""
    content: Optional[str] = None
    tool_calls: Optional[List[Dict[str, Any]]] = None


class SimpleLLM:
    """简化的LLM接口"""
    
    def __init__(self, api_key: str, model: str = "gpt-4o-mini", base_url: str = "https://api.openai.com/v1"):
        self.client = AsyncOpenAI(
            api_key=api_key,
            base_url=base_url
        )
        self.model = model
    
    async def chat(
        self, 
        messages: List[Dict[str, Any]], 
        system_prompt: Optional[str] = None,
        tools: Optional[List[Dict[str, Any]]] = None
    ) -> LLMResponse:
        """发送聊天请求"""
        pass
