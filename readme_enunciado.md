# Práctica: Fine-tuning de Stable Diffusion para Generación de Pokémons

Esta práctica consiste en realizar fine-tuning de un modelo Stable Diffusion utilizando LoRA (Low-Rank Adaptation) para generar imágenes de Pokémons personalizadas. Recurso: https://machinelearningmastery.com/fine-tuning-stable-diffusion-with-lora/

## Descripción

El objetivo es entrenar un modelo de generación de imágenes basado en Stable Diffusion v1.5, especializado en crear Pokémons. Para ello, utilizaremos la técnica LoRA, que permite adaptar modelos grandes de manera eficiente sin necesidad de reentrenar todo el modelo.

## Setup

- Docker y Docker Compose instalados
- IMPORTANTE: Cambiar el nombre del contenedor, servicio, imgen y rutas del docker-compose.yml

1. **Construir la imagen Docker:**
   ```bash
   docker-compose build
   ```

2. **Iniciar el contenedor:**
   ```bash
   docker-compose up -d
   ```

3. **Acceder al contenedor:**
   ```bash
   docker-compose exec fine-tune-amartinezf bash
   ```


## Pasos de la Práctica

### Paso 1: Fine-tuning del Modelo

**IMPORTANTE: Debes realizar el fine-tuning ANTES de probar el modelo.**

El fine-tuning es el proceso de entrenamiento que adapta el modelo base de Stable Diffusion para generar Pokémons. Este proceso puede tardar varias horas dependiendo de tu hardware.

1. **Dentro del contenedor, ejecuta el script de fine-tuning:**
   ```bash
   cd /app/src
   bash run_finte_tuning.sh
   ```

2. **El script realizará lo siguiente:**
   - Descargará el modelo base `runwayml/stable-diffusion-v1-5`
   - Descargará el dataset de Pokémons con captions (`svjack/pokemon-blip-captions-en-zh`)
   - Entrenará el modelo usando LoRA durante 15,000 pasos
   - Guardará los checkpoints cada 500 pasos en `/app/recursos/finetune_lora/pokemon/`

3. **Monitoreo del entrenamiento:**
   - Los checkpoints se guardan cada 500 pasos
   - El modelo final estará disponible en el checkpoint-15000
   - Puedes usar un checkpoint intermedio (por ejemplo, checkpoint-1500) para pruebas más rápidas


### Paso 2: Probar el Modelo Entrenado

**IMPORTANTE: Solo ejecuta este paso DESPUÉS de completar el fine-tuning.**

Una vez que el fine-tuning haya finalizado (o si quieres probar con un checkpoint intermedio), puedes generar imágenes de Pokémons con el modelo entrenado.

1. **Asegúrate de estar dentro del contenedor:**
   ```bash
   docker-compose exec fine-tune-amartinezf bash
   ```

2. **Ejecuta el script de prueba:**
   ```bash
   cd /app/src
   python test_model_after_fine_tune.py
   ```

3. **El script:**
   - Cargará el modelo base de Stable Diffusion
   - Cargará los pesos LoRA entrenados desde el checkpoint-1500
   - Generará una imagen con el prompt: "pink pokemon made of fire"
   - Guardará la imagen en `/app/resultados/pink_fire_pokemon.png`

4. **Personalizar la generación:**
   Puedes modificar el archivo `test_model_after_fine_tune.py` para:
   - Cambiar el prompt de generación
   - Usar un checkpoint diferente (modificar la ruta `model_path`)
   - Generar múltiples imágenes
   - Ajustar parámetros de generación

5. **Resultados:**
   Las imágenes generadas se guardan en `/app/resultados/`, que está montado en `/home/kucetina/workdata/results/` en tu sistema host.

## Estructura del Proyecto

```
practica_pokemons/
├── src/
│   ├── run_finte_tuning.sh          # Script para ejecutar el fine-tuning
│   ├── test_model_after_fine_tune.py # Script para probar el modelo entrenado
│   └── train_text_to_image_lora.py  # Script de entrenamiento (descargado automáticamente)
├── recursos/
│   └── finetune_lora/
│       └── pokemon/                  # Directorio donde se guardan los checkpoints
├── resultados/                       # Imágenes generadas (montado en host)
├── cache/                           # Cache de Hugging Face
├── docker-compose.yml
├── Dockerfile
└── requirements.txt
```

## Configuración del Fine-tuning

El script `run_finte_tuning.sh` está configurado con los siguientes parámetros:

- **Modelo base:** `runwayml/stable-diffusion-v1-5`
- **Dataset:** `svjack/pokemon-blip-captions-en-zh`
- **Resolución:** 512x512
- **Batch size:** 1 (con gradient accumulation de 4)
- **Learning rate:** 1e-04
- **Pasos de entrenamiento:** 15,000
- **Checkpoints:** Cada 500 pasos

Puedes modificar estos parámetros editando el script `run_finte_tuning.sh`.

## Ejemplos de Prompts

Una vez entrenado el modelo, puedes probar con diferentes prompts:

- "pink pokemon made of fire"
- "blue girly pokemon"
- "grey muscular pokemon"
- "A pokemon with blue eyes"
- "cute electric pokemon"
- "dark ghost pokemon"


## ✅ Checklist de la Práctica

- [ ] Configurar el entorno Docker
- [ ] Ejecutar el fine-tuning (Paso 1)
- [ ] Verificar que los checkpoints se guardaron correctamente
- [ ] Probar el modelo entrenado (Paso 2)
- [ ] Generar imágenes con diferentes prompts
- [ ] Revisar los resultados en `/home/kucetina/workdata/results/`

---

