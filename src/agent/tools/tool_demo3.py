from typing import Annotated

from langchain_core.tools import tool

@tool('calculate')
def calculate3(
        a: Annotated[float, '第一个需要输入的数字'],
        b: Annotated[float, '第一个需要输入的数字'],
        operation: Annotated[str, '运算类型，只能是add、subtract、multiply、divide中的任意一个']
) -> float:
    """工具函数： 计算两个数字的运算结果"""
    print(f"调用calculate工具，第一个数字：{a}， 第二个数字：{b}， 运算类型：{operation}")
    result = 0
    match operation:
        case 'add':
            result += a
        case 'subtract':
            result -= a
        case 'multiply':
            result *= a
        case 'divide':
            if b != 0:
                result /= a
            else:
                raise ValueError("除数不能为零")
    return result

# print(calculate3.name)
# print(calculate3.description)
# print(calculate3.args)
# print(calculate3.args_schema.model_json_schema())