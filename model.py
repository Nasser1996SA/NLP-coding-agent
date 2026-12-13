import torch
from transformers import AutoTokenizer, AutoModelForCausalLM
from peft import PeftModel
BASE='Qwen/Qwen2.5-Coder-1.5B-Instruct'
def load(adapter=None):
    t=AutoTokenizer.from_pretrained(BASE)
    device='mps' if torch.backends.mps.is_available() else 'cuda' if torch.cuda.is_available() else 'cpu'
    m=AutoModelForCausalLM.from_pretrained(BASE,torch_dtype=torch.float16 if device!='cpu' else torch.float32).to(device)
    if adapter: m=PeftModel.from_pretrained(m,adapter)
    return t,m.eval()
def prompt(task,name):
    return f'Write one Python function named {name}. Return only Python code, no explanation. Task: {task}'
def generate(pair,task,name,feedback=''):
    t,m=pair
    s=t.apply_chat_template([{'role':'user','content':prompt(task,name)+feedback}],tokenize=False,add_generation_prompt=True)
    x=t(s,return_tensors='pt').to(m.device)
    with torch.no_grad(): y=m.generate(**x,max_new_tokens=512,do_sample=False,pad_token_id=t.eos_token_id)
    code=t.decode(y[0,x.input_ids.shape[1]:],skip_special_tokens=True).strip()
    if '```' in code:
        code=code.split('```')[1]; code=code.removeprefix('python').strip()
    return code
