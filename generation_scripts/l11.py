import sys; sys.path.insert(0,"/home/claude/gen")
from common import put
L="L11"
put(L,"S1",[
("What does the AI blog-writing service produce?",["A full blog post in your style plus a custom header image","Only a list of keywords","A video script","A podcast transcript"],"A",4,"A full blog post in your style, plus a custom header image","Slide 4."),
("How many components make up the pipeline in the lecture?",["Eight","Five","Three","Twelve"],"A",6,"Eight components, one pipeline","Slide 6."),
("What is \"blind prompting\"?",["Adding instructions without testing them","Prompting without a model","Prompting with images only","Prompting in another language"],"A",11,"Blind prompting: adding instructions without testing them.","Slide 11."),
("How many interview questions does the interview prompt ask for?",["Exactly 5","Exactly 10","Exactly 3","At least 20"],"A",24,"Ask exactly 5 questions.","Slide 24."),
("What does PydanticOutputParser do?",["Validates the reply into typed Python objects","Draws images","Scrapes pages","Embeds documents"],"A",26,"The reply becomes typed Python objects","Slide 26."),
("Which vector database is used for retrieval in the lecture?",["Chroma","Pinecone","FAISS","Weaviate"],"A",32,"fetch relevant text for each section","Slide 32."),
("What does OnlyStoreAIMemory store?",["Only the AI's output","Only the user inputs","Both inputs and outputs","Nothing"],"A",34,"Skips the inputs Keeps the outputs","Slide 34."),
("What did the best style prompt in the experiment describe?",["7 traits","3 traits","12 traits","1 trait"],"A",47,"The best style prompt described 7 traits","Slide 47."),
("Which metric measures style similarity in the prompt optimization experiment?",["Embedding distance","Word count","Reading time","Click rate"],"A",45,"Measuring style with embedding distance","Slide 45."),
("Which UI framework is used for the prototype?",["Gradio","NextJS","Django","Flask"],"A",55,"Prototype Gradio or Streamlit","Slide 55."),
])
put(L,"S2",[
("According to the lecture, why does the mega-prompt \"Write over 1,000 words\" fall short on the Format principle?",["LLMs are poor at counting, so such constraints are often ignored","LLMs cannot write more than 500 words","Word limits are not allowed by APIs","Format rules make prompts cheaper"],"A",10,"LLMs are poor at counting; often ignored","Slide 10."),
("What is the purpose of the topic research step?",["Ground the post in what already ranks on Google","Generate images for the post","Translate the final post","Fine-tune the model"],"A",14,"Ground the post in what already ranks on Google","Slide 13."),
("Why does the lecture use chunk_overlap=400 with chunk_size=1500?",["Context carries across boundaries so ideas are not cut in half","It makes the chunks smaller","It removes duplicate pages","It lowers the temperature"],"A",18,"Context carries across boundaries, so ideas aren’t cut in half","Slide 18."),
("What does \"information gain\" refer to in the interview step?",["Insights not already covered in the research summaries","The number of tokens in a prompt","The speed of the pipeline","The size of the vector database"],"A",22,"insights not found anywhere else","Slide 22."),
("What does the role in the interview prompt (\"content SEO researcher\") accomplish?",["It sets the persona for the model","It limits the output to 5 words","It sets the sampling temperature","It selects the vector database"],"A",25,"“You are a content SEO researcher” sets the persona","Slide 25."),
("Why is only the AI's output stored in OnlyStoreAIMemory?",["Huge prompts full of retrieved documents never enter memory","Inputs are always empty","Outputs are cheaper to retrieve","Memory cannot store user text"],"A",34,"Huge prompts full of retrieved documents never enter memory: no bloat","Slide 34."),
("What happens in the retry loop when the context overflows?",["It retries with one fewer retrieved document","It ends the program","It doubles the chunk size","It skips the section"],"A",35,"k -= 1   # retry with one fewer document","Slide 35."),
("A section prompt says \"Never copy them: that is plagiarism.\" What is this line's purpose?",["A guardrail against copying retrieved documents","A format rule for Markdown","A request for more retrieval","A style instruction"],"A",37,"Never copy them: that is plagiarism.","Slide 37."),
("You want a blog image that stays on-brand without training a model. What does the lecture suggest?",["Name a style such as Corporate Memphis in the prompt","Train a Dreambooth model every time","Ask the user to draw one","Use only stock photos"],"A",51,"naming a style in the prompt goes a long way","Slide 51."),
("A prototype is needed quickly to learn what to build. Which stack does the lecture recommend?",["Gradio or Streamlit in Python","NextJS with Tailwind CSS","A custom Java server","A native mobile app"],"A",55,"Prototype Gradio or Streamlit","Slide 55."),
])
put(L,"S3",[
("Which five principles of prompting are recapped in the lecture?",["Direction, format, examples, evaluation, dividing labor","Speed, cost, size, accuracy, reach","Role, task, input, output, memory","Plan, retrieve, write, edit, publish"],"A",5,"Give Direction Specify Format Provide Examples Evaluate Quality Divide Labor","Slide 5."),
("Which library does the lecture use to scrape pages with a real browser?",["pytest-playwright with Chromium","html2text only","pandas","nest_asyncio"],"A",15,"pytest-playwright Headless browser automation for scraping","Slide 15."),
("What does temperature=0 give in the summarization step?",["Consistent, factual summaries","Creative summaries","Random summaries","Longer summaries"],"A",17,"Consistent, factual summaries","Slide 17."),
("What is the title of the outline Pydantic model?",["BlogOutline","BlogPlan","PostOutline","SectionList"],"A",29,"class BlogOutline(BaseModel):","Slide 29."),
("Why does the section prompt tell the model to ignore documents if not useful?",["So irrelevant retrieved text does not distract the writing","So the model uses fewer tokens in the output","So memory is cleared","So the images are skipped"],"A",37,"Ignore them if not useful.","Slide 37."),
("Which trick forces a bullet list in the style-extraction prompt?",["Ending the prompt with a dash","Writing in capital letters","Adding a temperature","Using JSON mode"],"A",41,"end the prompt with “-” to force a bullet list","Slide 41."),
("How many runs per test case does the lecture suggest for reliable results?",["10 or more","1","2","3 only"],"A",46,"runs per test case — responses are nondeterministic","Slide 46."),
("Why does the lecture suggest fine-tuning may need at least about 50 samples?",["OpenAI's guidance on matching style","Because prompts are limited to 50 words","Because Gradio needs 50 users","Because SDXL needs 50 steps"],"A",48,"with at least ~50 samples (OpenAI’s guidance)","Slide 48."),
("A team's headline prompts all look good. How does the lecture suggest choosing the best?",["A/B test with human thumbs up or down and compare average score","Pick the longest title","Choose by token count only","Use the first one"],"A",49,"Thumbs up or down, by a human","Slide 49."),
("Why would a team add a feedback mechanism to the Gradio UI?",["Human feedback surfaces edge cases to fix","It speeds up the GPU","It removes the need for prompts","It trains Stable Diffusion"],"A",57,"Feedback mechanisms surface edge cases to fix","Slide 57."),
])
put(L,"S4",[
("What input does the AI blog-writing service need from the user?",["A topic plus answers to questions the AI asks","A finished draft","A list of images","A style guide only"],"A",4,"A topic, plus your answers to questions the AI asks you","Slide 4."),
("Which tool provides Google SERP results in the research step?",["SerpAPI","Playwright","Chroma","Gradio"],"A",14,"Google SERP via SerpAPI","Slide 14."),
("How many URLs are taken by default for scraping?",["3","1","10","20"],"A",20,"Default: 3 URLs","Slide 20."),
("Why does the lecture define format instructions via get_format_instructions()?",["To describe the schema the reply must follow","To set the temperature","To pick the retriever","To save the file"],"A",26,"get_format_instructions() describes the schema","Slide 26."),
("What do the three inputs of the outline chain consist of?",["Topic, SERP summaries and interview Q&A","Topic, images and style guide","Keywords, tone and length","Title, slug and meta description"],"A",28,"Topic SERP summaries Interview Q&A","Slide 28."),
("What does LCEL chain a prompt template with?",["The model and a Pydantic parser","A database and a UI","An image model and a sampler","A tokenizer and a scraper"],"A",30,"prompt template | the model | Pydantic parser","Slide 30."),
("What query is used to search Chroma for each section?",["The sub-heading title","The blog topic","The user's name","The previous section"],"A",33,"Sub-heading title as the search query","Slide 33."),
("Which part of the memory design keeps the model aware of what it already wrote?",["Storing the AI's outputs","Storing the retrieved documents","Storing the SERP pages","Storing the interview questions"],"A",34,"The model knows what it already wrote","Slide 34."),
("The meta-prompt step has one AI write a prompt for another. Which model generates the final image?",["Stability AI SDXL","DALL-E","Midjourney","Imagen"],"A",52,"Stability AI SDXL generates 1024×1024","Slide 52."),
("A team wants to share an early Gradio demo publicly. What does the lecture suggest?",["demo.launch(share=True) for a public link","Deploy a NextJS app first","Email the code","Use a local-only link"],"A",56,"demo.launch(share=True)   # public link for early users","Slide 56."),
],analysis="For each question I copied the supporting text from the cited slide, answered from it alone and confirmed that only one option is supported; items with two defensible options were rewritten.")
