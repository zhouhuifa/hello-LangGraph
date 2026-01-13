from langchain_chroma import Chroma
from langchain_core.documents import Document
from langchain_openai import OpenAIEmbeddings

from agent.env_utils import XIAOAI_API_KEY, XIAOAI_BASE_URL

#

openai_embedding = OpenAIEmbeddings(
    api_key=XIAOAI_API_KEY,
    base_url=XIAOAI_BASE_URL,
    model='text-embedding-3-large',
    dimensions=512,
)

vector_store = Chroma(
    collection_name='t_news',
    embedding_function=openai_embedding,
    persist_directory='../chroma_db'
)

document_1 = Document(
    page_content="亲，S码目前还有库存哦！点击商品页“立即购买”选择S码即可，库存有限，建议尽快下单呢～",
    metadata={"source": "type1"}
)

document_2 = Document(
    page_content="亲，蓝色款预计3天后补货，您可点击“订阅补货”接收通知，到货第一时间提醒您！",
    metadata={"source": "type1"}
)

document_3 = Document(
    page_content="亲，蓝色款预计3天后补货，您可点击“订阅补货”接收通知，到货第一时间提醒您！",
    metadata={"source": "type1"}
)

document_4 = Document(
    page_content="亲，您可在订单页点“申请售后”→选“质量问题”→上传清晰照片，我们24小时内审核，审核通过后寄回地址会发您，全程无忧！",
    metadata={"source": "type1"}
)

document_5 = Document(
    page_content="亲，物流信息可能延迟更新，已帮您联系快递公司加急处理，预计今天下午更新，您可随时在订单页查看实时动态～",
    metadata={"source": "type1"}
)

document_6 = Document(
    page_content="亲，可能是银行限额或网络问题，建议您：①检查银行卡余额 ②换支付宝/微信支付 ③若仍失败，我帮您重发支付链接！",
    metadata={"source": "type1"}
)

document_7 = Document(
    page_content="亲，优惠券需在“结算页”选择“使用优惠券”，且订单金额需≥满减门槛哦！您可截图发我，我帮您核对～",
    metadata={"source": "type1"}
)

document_8 = Document(
    page_content="亲，很抱歉！质量问题我们支持7天无理由退换，您拍下问题照片发我，审核后免费寄回，运费我们承担～",
    metadata={"source": "type1"}
)
document_9 = Document(
    page_content="亲，活动要求满200元才可用，您可加购1元商品凑单，或选择其他满减活动，我帮您找更划算的方案！",
    metadata={"source": "type1"}
)
document_10 = Document(
    page_content="亲，可以！下单时备注“开票”+公司名称/税号，我们发货后寄电子发票到您邮箱，支持税前/税后开票～",
    metadata={"source": "type1"}
)
document_11 = Document(
    page_content="亲，全国包邮（新疆部分偏远地区需+10元运费），下单时会自动显示运费，您可直接确认，不额外加价！",
    metadata={"source": "type1"}
)
document_12 = Document(
    page_content="亲，推荐搭配同系列针织开衫，显瘦又百搭！您可点“搭配推荐”查看，或我给您发搭配图～",
    metadata={"source": "type1"}
)
document_13 = Document(
    page_content="亲，双11主会场活动截止11月11日23:59，现在下单还能享满减，错过要等明年啦！",
    metadata={"source": "type1"}
)
document_14 = Document(
    page_content="亲，7天内可申请无理由退换（质量问题不限时），收到货后请保留包装，方便我们快速处理～",
    metadata={"source": "type1"}
)
document_15 = Document(
    page_content="亲，我们是品牌授权店，支持官方验真！您收货后扫码或联系品牌方验证，假一赔十，放心购！",
    metadata={"source": "type1"}
)
document_16 = Document(
    page_content="亲，质量问题/发错货运费我们承担；个人原因需您承担，具体看退货原因，我帮您备注清楚～",
    metadata={"source": "type1"}
)
document_17 = Document(
    page_content="亲，可能是支付超时了，建议您：①重新下单 ②点击“重新支付” ③若仍失败，我帮您申请延长付款时间！",
    metadata={"source": "type1"}
)
document_18 = Document(
    page_content="亲，退款审核通过后需3-7个工作日到账（银行处理时间），您可在支付宝账单查明细，我帮您加急催促～",
    metadata={"source": "type1"}
)
document_19 = Document(
    page_content="亲，会员享专属折扣+生日礼包+优先发货！您在店铺首页点“会员中心”可查看权益，开通后立即生效～",
    metadata={"source": "type1"}
)
document_20 = Document(
    page_content="亲，因屏幕显示差异可能有色差，但若明显不符，我们支持7天无理由退换！您拍下实物图，我帮您快速处理～",
    metadata={"source": "type1"}
)
documents = [document_1,
             document_2,
             document_3,
             document_4,
             document_5,
             document_6,
             document_7,
             document_8,
             document_9,
             document_10,
             document_11,
             document_12,
             document_13,
             document_14,
             document_15,
             document_16,
             document_17,
             document_18,
             document_19,
             document_20,
             ]

ids = ['id' + str(i+1) for i in range(len(documents))]
vector_store.add_documents(documents, ids=ids)
# results = vector_store.similarity_search_with_score('可以开发票吗', k=1, filter={"source": 'type1'})
# for res, score in results:
#     print(type(res))
#     print(res.id)
#     print(f"* [Score={score:3f}]{res.page_content}[{res.metadata}]")
