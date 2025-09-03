from agents import Runner, set_tracing_disabled
from my_agents.general_agent import assistant
from my_tool.get_hotel_info import get_hotel_by_name


set_tracing_disabled(True)

hotel_name = input("Enter your Hotel Name: ")
res = get_hotel_by_name(hotel_name)
result = Runner.run_sync(starting_agent = assistant, input = res)

print(result.final_output)

