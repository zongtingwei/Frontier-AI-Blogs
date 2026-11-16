"""Publisher names shared by ingestion, indexes and the reading site."""
PUBLISHERS = {
    'openai': {'name':'OpenAI', 'region':'US', 'color':'#167d65'},
    'anthropic': {'name':'Anthropic', 'region':'US', 'color':'#c47550'},
    'google': {'name':'Google', 'region':'US', 'color':'#4285f4'},
    'qwen': {'name':'阿里 Qwen', 'name_en':'Alibaba Qwen', 'region':'CN', 'color':'#6554c0'},
    'tencent': {'name':'腾讯混元', 'name_en':'Tencent Hunyuan', 'region':'CN', 'color':'#1986df'},
    'bytedance': {'name':'字节豆包', 'name_en':'ByteDance Seed', 'region':'CN', 'color':'#00a1a7'},
}
LABELS = {key: value['name'] for key,value in PUBLISHERS.items()}
EN_LABELS = {key: value.get('name_en',value['name']) for key,value in PUBLISHERS.items()}
OFFICIAL_HOSTS = {'openai.com','developers.openai.com','learn.chatgpt.com','www.anthropic.com','claude.com','claude.dev','alignment.anthropic.com','transformer-circuits.pub','blog.google','cloud.google.com','deepmind.google','workspaceupdates.googleblog.com','qwen.ai','qwenlm.github.io','hunyuan.tencent.com', 'api.hunyuan.tencent.com','www.tencent.com','seed.bytedance.com'}
