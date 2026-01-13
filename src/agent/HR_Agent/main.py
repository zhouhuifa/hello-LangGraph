from langchain_community.document_loaders import PyPDFLoader, PyMuPDFLoader

from src.agent.my_llm import llm_gpt

# loader = PyPDFLoader(file_path='a.pdf')
loader = PyMuPDFLoader(file_path='a.pdf')

# 加载PDF并按页面分割（返回Document对象列表）
pages = loader.load_and_split()

# 2. 拼接所有页面的文本内容
docs = ""
for item in pages:
    # page_content是Document对象中存储文本内容的核心属性
    docs += item.page_content

# 3. 配置提示词模板
from langchain_core.prompts import ChatPromptTemplate

# 定义总结用的提示词模板，{context}是动态填充的PDF文本内容
template = """
{context}
将上面的内容按照个人基本信息、专业技能、工作经历、自我评价与荣誉和兴趣爱好5个方面进行归纳总结,并以markdown格式输出
"""


# 将模板转换为LangChain可调用的Prompt对象
# prompt = ChatPromptTemplate.from_template(template)
prompt = ChatPromptTemplate.from_messages([
    ('system', "你是一个HR助手，你需要对应聘者的简历进行评分,评分的指标为学历(本科为10分，博士为20分)、年龄（28岁为满分20分，离28岁越远分数越小）、专业技能（根据应聘者的拥有的技能在其所学专业的深度与广度进行评分，满分30分）、工作经验（主要根据工龄、所在职位、公司规模评分，满分30分），满分为100分。并以百分数的形式给出和当前岗位JD的匹配度。岗位JD的每一项要求都很重要，需要严格对比应聘者简历和岗位JD。并且匹配度不能和评分一致，评分是不考虑岗位需求仅对应聘者基本情况和技术能力的计算，匹配度是应聘者的基本情况和技术能力是否满足岗位需求的计算。"
               "以下是岗位JD：1.担任线上少儿编程主讲老师，进行一对多教学授课，能够使用通俗易懂亲和有趣的语言为学员讲解"
               "2.做好约课、备课、授课、熟课、课中记录、课后作业点评等，为学员提供高水平的教学，"
               "3.根据学员情况制定学习培养方案，及时提供帮助辅导保持与学员、家长的良好互动关系，提升学员学习效果，完成后续课程报名和续费"
               "4.积极协助教研、技术等部门不断优化和完善产品质量和体验;"
               "5.完成上级交待的其他工作。"
                "6.任职资格:1.统招本科(含)以上学历，计算机或理工科类专业优先，具有一定的计算机专业能力;年龄25-35岁。"
                       "2.热爱教育行业，喜欢与孩子打交道，熟悉教育规律，了解一定的教学方法，有中小学授课经验或社群营销经验优先;"
                       "3.沟通表达能力优秀，普通话标准，亲和力强，目标感及抗压能力强."),
    ('human', template),
])


# 4. 配置大模型和输出解析器
from langchain_core.output_parsers import StrOutputParser

# 初始化输出解析器（将LLM的输出转换为字符串）
outputParser = StrOutputParser()

# 5. 构建链式调用并执行总结
# LangChain的Runnable接口：Prompt -> LLM -> 输出解析器
chain = prompt | llm_gpt | outputParser

# 调用链，传入PDF文本内容作为context参数
result = chain.invoke({"context": docs})

# 打印总结结果
print(result)

