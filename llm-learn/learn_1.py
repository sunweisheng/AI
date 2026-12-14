from transformers import AutoModelForCausalLM, AutoTokenizer, MetalConfig, pipeline

#model_id = "microsoft/Phi-3-mini-4k-instruct"
model_id = "Qwen/Qwen2.5-0.5B-Instruct"
tokenizer = AutoTokenizer.from_pretrained(model_id)
model = AutoModelForCausalLM.from_pretrained(
    model_id,
    dtype="auto",
    #quantization_config=MetalConfig(bits=4),
    device_map="mps",
)

generator = pipeline(
    "text-generation",
    model=model,
    tokenizer=tokenizer,
    return_full_text=False,
    max_new_tokens=500,
    do_sample=False
)

messages=[
    {"role":"user","content":"Create a funny joke about chickens."}
]

output = generator(messages)
print(output[0]["generated_text"])



