from datasets import load_dataset
from transformers import AutoTokenizer,AutoModelForCausalLM,Trainer,TrainingArguments,DataCollatorForSeq2Seq
from peft import LoraConfig,get_peft_model
import torch,ast
from model import BASE,prompt

def main():
    ds=load_dataset('google-research-datasets/mbpp','sanitized',split='train')
    t=AutoTokenizer.from_pretrained(BASE)
    m=AutoModelForCausalLM.from_pretrained(BASE,torch_dtype=torch.float32)
    m=get_peft_model(m,LoraConfig(r=8,lora_alpha=16,target_modules=['q_proj','v_proj'],task_type='CAUSAL_LM'))
    def encode(r):
        name=next(n.name for n in ast.parse(r['code']).body if isinstance(n,ast.FunctionDef))
        p=t.apply_chat_template([{'role':'user','content':prompt(r['prompt'],name)}],tokenize=True,add_generation_prompt=True)
        a=t(r['code']+t.eos_token,add_special_tokens=False).input_ids
        ids=(p+a)[:1024]
        return dict(input_ids=ids,attention_mask=[1]*len(ids),labels=([-100]*len(p)+a)[:1024])
    ds=ds.filter(lambda r: valid(r['code'])).map(encode,remove_columns=ds.column_names)
    trainer=Trainer(model=m,args=TrainingArguments(output_dir='checkpoints',per_device_train_batch_size=1,gradient_accumulation_steps=8,num_train_epochs=2,learning_rate=1e-4,fp16=True,seed=42,report_to='none',logging_steps=5,save_strategy='no'),train_dataset=ds,data_collator=DataCollatorForSeq2Seq(t,padding=True))
    trainer.train(); m.save_pretrained('adapter'); t.save_pretrained('adapter')
def valid(code):
    try: return any(isinstance(n,ast.FunctionDef) for n in ast.parse(code).body)
    except SyntaxError: return False
if __name__=='__main__': main()
