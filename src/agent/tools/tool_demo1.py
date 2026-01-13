from langchain_core.tools import tool


@tool
def calculate(a: float, b: float, operation: str) -> float:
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

# print(calculate.name)
# print(calculate.description)
# print(calculate.args)
# print(calculate.args_schema.model_json_schema())