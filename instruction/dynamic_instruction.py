from agents import RunContextWrapper


def dynamic_instruction(ctx:RunContextWrapper):

    return f"User name {ctx.context["name"]},  you are helpful assistant"