
from agents import Agent
from configuration.config import MODEL
from instruction.dynamic_instruction import dynamic_instruction
from my_tool import get_hotel_info



assistant = Agent(
    name = "Assistant Agent",
    instructions = dynamic_instruction,
    model = MODEL,  
    tools = [get_hotel_info]
)
