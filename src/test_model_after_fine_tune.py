# resource: https://machinelearningmastery.com/fine-tuning-stable-diffusion-with-lora/

from diffusers import AutoPipelineForText2Image
import torch

model_path = "/app/recursos/finetune_lora/pokemon/checkpoint-1500"

pipeline = AutoPipelineForText2Image.from_pretrained(
    "runwayml/stable-diffusion-v1-5",
    torch_dtype=torch.float16
).to("cuda")

pipeline.load_lora_weights(model_path, weight_name="pytorch_lora_weights.safetensors")
image = pipeline("pink pokemon made of fire").images[0]
image.save("/app/resultados/pink_fire_pokemon.png")


