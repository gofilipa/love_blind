from transformers import (
    pipeline,
    AutoModelForCausalLM,
    AutoTokenizer,
)
from datasets import load_dataset

model= AutoModelForCausalLM.from_pretrained("models/gpt2-LoveIsBlind-pods-tuned-all-sentences")
tokenizer = AutoTokenizer.from_pretrained("models/gpt2-LoveIsBlind-pods-tuned-all-sentences")
pipe_pods = pipeline('text-generation', model=model, tokenizer=tokenizer, max_length=50)

model = AutoModelForCausalLM.from_pretrained("models/gpt2-LoveIsBlind-postpods-tuned-all-sentences")
tokenizer = AutoTokenizer.from_pretrained("models/gpt2-LoveIsBlind-postpods-tuned-all-sentences")
pipe_postpods = pipeline('text-generation', model=model, tokenizer=tokenizer, max_length=50)

# get all the prompts from inference_pods_tuned.ipynb and inference_postpods_tuned.ipynb
prompts = [
    # "Love is",
    # "Falling in love",
    # "He is",
    # "She is",
    # "He makes me feel",
    # "She makes me feel",
    # "She's feminine because",
    # "He's masculine because",
    # "Femininity is",
    # "Masculinity is",
    # "I love",
    # "I",
    # "I am",
    # "The future",
    # "In the past",
    # "Family is",
    # "Children are",
    # "Kids are",
    # "I want kids because",
    # "I want",
    # "I want someone who",
    # "I prefer",
    # "I need",
    # "I feel",
    # "I hope",
    # "My body feels",
    # "My soul",
    # "Sex is",
    # "Having sex is",
    # "Your body",
    # "Your body makes me feel",
    # "Your body makes me feel like",
    # "My body makes me feel",
    # "My body makes me feel like",
    # "Being intimate with you",
    # "Kissing you",
    # "Holding you",
    # "Touching you",
    # "I want to touch",
    # "I don't want to touch",
    # "I want to kiss",
    # "I don't want to kiss",
    # "I want to have sex because",
    # "I don't want to have sex because",
    # "Physical touch is",
    # "Physical touch is not",
    "When you touch me",
    "When I touch you",
    "I touch you",
    "When we touch",
    "Touching you",
    "Touching me",
    "I like to be touched when",
    # "Physically",
    # "Emotionally",
    # "The thing is",
    # "It's important that",
    # "It's natural that",
    # "It's normal to be",
    # "It's weird that",
    # "I don't",
    # "I don't want",
    # "I don't need",
    # "I hate that ",
    # "I don't understand how",
    # "I'm afraid that",
    # "I'm scared that",
]

# Save the generated examples to a text file
with open("outputs_pods_touch.txt", "w") as f:
    for prompt in prompts:
        for i in range(15):
            # max length is 50  (should be enough for a sentence)           
            f.write(pipe_pods(prompt, max_length=50, do_sample=True, top_k=50, top_p=0.95, temperature=0.7)[0]['generated_text'] + "\n")
        f.write("\n")

with open("outputs_postpods_touch.txt", "w") as f:
    for prompt in prompts:
        for i in range(15):
            f.write(pipe_postpods(prompt, do_sample=True, top_k=50, top_p=0.95, temperature=0.7)[0]['generated_text'] + "\n")
        f.write("\n")
