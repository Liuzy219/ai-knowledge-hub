from src.models.developer import Developer
from src.services import llm_service
from src.services.llm_service import generate

def get_developer_name(developer : Developer) -> str:
    return developer.name

def get_skill_count(developer : Developer) -> int:
    return len(developer.skills)

def get_skill_list(developer : Developer) -> list[str]:
    return developer.skills

# def introduce(name : str, experience : int) -> str:
#     return f"我是: {name}, 我有{experience}年的开发经验。"

def introduce(developer: Developer) -> str:

    city = developer.city or "未知"

    prompt = f"""
请帮我介绍一个软件工程师。

姓名:
{developer.name}

经验:
{developer.experience}年

技能:
{"、".join(developer.skills)}

城市:
{city}

要求:
生成一段专业的中文职业介绍。
"""

    return generate(prompt)