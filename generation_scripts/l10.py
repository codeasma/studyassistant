import sys; sys.path.insert(0,"/home/claude/gen")
from common import put
L="L10"
put(L,"S1",[
("Which library is used to run Stable Diffusion in the lecture's inference pipeline?",["Hugging Face diffusers","LangChain","FAISS","scikit-learn"],"A",3,"Installation via Hugging Face diffusers library","Slide 3."),
("What does .to(\"cuda\") do in the pipeline code?",["Moves the model to the GPU for faster computation","Saves the image","Downloads the model","Sets the seed"],"A",4,".to(\"cuda\"): Moves model to GPU for faster computation.","Slide 4."),
("What does a seed of -1 mean in AUTOMATIC1111?",["Random","Fixed","Disabled","Negative prompt"],"A",9,"Seed: -1 for random, fixed for reproducibility.","Slide 9."),
("Which sampler does the lecture recommend?",["DPM++ 2M Karras","Euler a","DDIM","PLMS"],"A",9,"Sampler: DPM++ 2M Karras recommended.","Slide 9."),
("What does (word:1.5) do in a prompt?",["Gives the word 1.5x weight","Removes the word","Repeats the word 1.5 times","Lowers the weight to 0.5"],"A",10,"(word:1.5) = 1.5x weight","Slide 10."),
("What does denoising strength 1 mean in Img2Img?",["A completely new image","No change","Low change","Only upscaling"],"A",11,"1 = completely new image","Slide 11."),
("How many images does DreamBooth require for a subject or style?",["5-30","1-2","100-200","1,000+"],"A",17,"Requires 5–30 images of subject/style.","Slide 17."),
("How large is the SDXL 1.0 model compared with v1.5?",["6.6B parameters versus 0.98B","0.98B versus 6.6B","3B versus 1B","12B versus 6B"],"A",19,"SDXL v1.0: 6.6B parameters vs. 0.98B in v1.5.","Slide 19."),
("Which ControlNet model is used for human pose replication?",["OpenPose","Canny","Depth","Scribble"],"A",15,"OpenPose Human pose replication","Slide 15."),
("What is Dream Studio?",["Stability AI's hosted web service with a credit system","A local GUI for Windows","A DreamBooth plugin","A segmentation model"],"A",6,"Dream Studio: Web interface similar to DALL-E, uses credit system.","Slide 6."),
])
put(L,"S2",[
("According to the lecture, why would someone use advanced techniques beyond basic prompt engineering?",["They offer greater creative control and custom model training","They require less technical skill","They replace the need for GPUs","They remove the need for prompts"],"A",2,"Advanced techniques offer greater creative control and enable custom model training.","Slide 2."),
("What is the role of torch.float16 in the pipeline?",["Half-precision for speed and memory efficiency","Full precision for better colors","A random seed generator","A GPU installer"],"A",4,"torch.float16: Half-precision for speed and memory efficiency.","Slide 4."),
("What does the guidance_scale parameter appear as in the image generation code?",["guidance_scale=7","guidance_scale=50","guidance_scale=1024","guidance_scale=0"],"A",5,"guidance_scale=7","Slide 5."),
("What is a negative prompt used for in AUTOMATIC1111?",["Excluding concepts from the image","Increasing the seed","Upscaling the output","Loading a model"],"A",9,"Prompt & Negative Prompt: Guide and exclude concepts.","Slide 9."),
("What is the difference between (word) and ((word)) in prompt weighting?",["(word) is 1.1x emphasis and ((word)) is 1.21x","(word) is 1.21x and ((word)) is 1.1x","Both are 1.5x emphasis","(word) de-emphasizes and ((word)) emphasizes"],"A",10,"(word) = 1.1x emphasis ○ ((word)) = 1.21x","Slide 10."),
("How does inpainting differ from outpainting?",["Inpainting regenerates a masked part; outpainting extends beyond borders","Inpainting extends borders; outpainting masks a part","Both extend the image only","Both upscale the image"],"A",12,"Inpainting: Mask part of an image and regenerate.","Slide 12."),
("What does the Control Weight parameter in ControlNet set?",["The influence strength","The image size","The seed value","The training time"],"A",14,"Control Weight (influence strength)","Slide 14."),
("A designer wants to turn a hand-drawn sketch into an image. Which ControlNet model fits?",["Scribble","Depth","SoftEdge","Segmentation"],"A",15,"Scribble Hand-drawn sketch guidance","Slide 15."),
("A user wants to make a small change to a masked area and keep the rest. Which denoising range does the lecture suggest?",["0.2–0.4","0.8–1.0","1.5–2.0","0 only"],"A",12,"Use low denoising (0.2–0.4) for small changes.","Slide 12."),
("A user wants a consistent AI avatar of themself. Which technique matches the lecture's use cases?",["DreamBooth fine-tuning","Upscaling","Aspect ratio presets","Prompt alternation"],"A",17,"Use Cases: Personal AI avatars","Slide 17."),
])
put(L,"S3",[
("What is AUTOMATIC1111?",["A feature-rich local web interface for Stable Diffusion","A hosted API from Stability AI","A fine-tuning method","A segmentation model"],"A",7,"AUTOMATIC1111: Feature-rich local web interface for Stable Diffusion.","Slide 7."),
("Which GPU types can run Stable Diffusion locally according to the lecture?",["NVIDIA/AMD GPU or Apple Silicon","Only NVIDIA GPUs","Only CPUs","Only cloud TPUs"],"A",3,"NVIDIA/AMD GPU o Apple Silicon (M1/M2/M3)","Slide 3."),
("What address is used to access AUTOMATIC1111 after installation?",["http://127.0.0.1:7860","http://localhost:80","http://127.0.0.1:3000","https://api.stability.ai"],"A",8,"Access at http://127.0.0.1:7860","Slide 8."),
("What is the recommended number of sampling steps for a balance of speed and quality?",["20–50","1–5","100–150","200+"],"A",9,"Sampling Steps: 20–50 for balance of speed/quality.","Slide 9."),
("What does the CFG scale of 15+ imply?",["Strict prompt adherence","Balanced output","Random output","Faster sampling"],"A",9,"CFG Scale: 7 = balanced, 15+ = strict prompt adherence.","Slide 9."),
("Which upscaler does the lecture recommend?",["R-ESRGAN 4x+","Lanczos","Nearest","ESRGAN 1x"],"A",13,"R-ESRGAN 4x+ recommended","Slide 13."),
("What is the role of SAM in the workflow?",["Automatic image segmentation, e.g. for masks","Prompt weighting","Model fine-tuning","Sampler selection"],"A",16,"SAM: Meta’s model for automatic image segmentation.","Slide 16."),
("How long does DreamBooth training take on a GPU according to the lecture?",["About 45–60 minutes","About 5 minutes","About 10 hours","About 3 days"],"A",17,"Training time: ~45–60 minutes on GPU.","Slide 17."),
("A user wants an image with a precise human pose copied from a photo. Which ControlNet model is appropriate?",["OpenPose","Canny","Depth","Segmentation"],"A",15,"OpenPose Human pose replication","Slide 15."),
("A user wants to extend a picture beyond its original borders. Which technique fits?",["Outpainting","Inpainting","Upscaling","DreamBooth"],"A",12,"Outpainting: Extend image beyond borders","Slide 12."),
])
put(L,"S4",[
("What does the lecture say is often enough for simple AI image generation?",["Basic prompt engineering","ControlNet","DreamBooth","SDXL refiner"],"A",2,"Basic prompt engineering is often enough for simple AI image generation.","Slide 2."),
("What is the approximate price for 1,000 Dream Studio credits?",["About $10","About $1","About $100","About $0.10"],"A",6,"Pricing: ~$10 for 1,000 credits (~5,000 images).","Slide 6."),
("In prompt editing [from:to:when], what does the third value control?",["When the switch happens","The weight of the first word","The seed","The sampler"],"A",10,"Prompt Editing (Switching): [from:to:when]","Slide 10."),
("What does denoising strength 0 mean in Img2Img?",["No change","A completely new image","Maximum change","Upscaling only"],"A",11,"0 = no change","Slide 11."),
("Which tab holds the SD Upscale script?",["Img2Img","Txt2Img","Extras","Settings"],"A",13,"Use SD Upscale script in Img2Img tab.","Slide 13."),
("Why would the SDXL refiner use a switch-at value such as 0.6 at 30 steps?",["It controls when the refiner takes over from the base model","It sets the seed","It selects the sampler","It sets the CFG scale"],"A",19,"Switch at parameter: Controls when refiner takes over","Slide 19."),
("What kind of model file does DreamBooth output?",["A new model file of about 2 GB","A text prompt","A 2D image","A vector index"],"A",17,"Output: New model file (≈2 GB) for use in AUTOMATIC1111.","Slide 17."),
("Which resolution preset for XL 1:1 appears in resolutions.txt?",["1024, 1024","512, 512","768, 512","1216, 832"],"A",20,"XL1:1, 1024, 1024","Slide 20."),
("A user gets small images and wants a bigger version by repeating a process. Which does the lecture describe?",["SD Upscale can be repeated to double size multiple times","Inpainting repeated","DreamBooth repeated","Prompt weighting repeated"],"A",13,"Can be repeated to double size multiple times.","Slide 13."),
("To separate an object from the background, which extension does the lecture mention?",["sd-webui-segment-anything","sd-webui-ar","diffusers","ftfy"],"A",16,"Install via sd-webui-segment-anything extension.","Slide 16."),
],analysis="For each question I copied the supporting sentence from the cited slide, answered it from that sentence alone and confirmed no other option is supported.")
