# Stock Metadata Generator

Free, browser-only tool that writes stock metadata (title, description, keywords, categories, flags) for **photos, illustrations, vectors and videos**, using your own **Gemini** (or Grok) API key. No server, no install, no GPU.

## AI providers
| Kind | Providers |
|---|---|
| Free / free tier | Google Gemini, Groq, OpenRouter (free models), NVIDIA (needs `serve.py`), Mistral, Hugging Face, Cohere |
| Paid | OpenAI, Anthropic Claude, xAI Grok, Together AI, DeepInfra, Alibaba Qwen |
| Local, free and offline | Ollama, LM Studio (nothing leaves your PC) |
| Other | Any OpenAI-compatible API (enter its base URL) |

- **List models** asks the provider which models your key can use. On OpenRouter it shows only models that can read images, with FREE ones first.
- **Backup provider:** if the main provider fails or hits its daily limit, the file is sent to the backup instead. Choose the backup in the main list once to save its key and model.
- Pick a model that can read images ("vision" models). A text-only model returns an error.
- Every provider above accepts direct calls from a web page, except NVIDIA. For NVIDIA, start the page with `Start generator.bat` (or `python serve.py`): this small local helper passes NVIDIA requests through your PC. It listens only on 127.0.0.1, forwards only to NVIDIA, and never stores your key.
- Fireworks, SambaNova, GitHub Models, Moonshot and Zhipu also block web pages. Use their models through OpenRouter, or add them to `PROXIES` in `serve.py`.
- OpenAI hides error details from web pages, so a wrong key shows up as a "Network/CORS error".
- Ollama and LM Studio: open the page from `http://127.0.0.1` (see below). For LM Studio, also turn on "Enable CORS" in its server settings.

## Supported files
| Type | Formats | How the preview is made |
|---|---|---|
| Photos / illustrations | JPG, JPEG, PNG, WEBP, GIF, BMP, AVIF | Browser |
| | TIFF | Browser, or UTIF.js (loaded on demand) |
| | PSD | ag-psd (loaded on demand). Needs "Maximize compatibility", or drop a same-name JPG with it |
| Vectors | SVG, PDF | Browser / pdf.js |
| | EPS, AI | Ghostscript (WebAssembly) |
| Video | MP4, MOV (H.264/HEVC), M4V, WEBM | Several frames are taken in the browser and sent together |
| | ProRes MOV, AVI, MXF, MPG, MKV, WMV | Only with a same-name JPG frame next to it (browsers cannot decode these) |

Files with the same name are one item: `art.eps` + `art.jpg` are processed once, and the JPG is used as the preview.

## Exports
| Button | For | Columns |
|---|---|---|
| Adobe Stock CSV | Adobe Stock | Filename, Title, Keywords (max 49), Category, Releases |
| Shutterstock CSV | Shutterstock (Storyblocks also accepts it) | Filename, Description, Keywords, Categories, Illustration, Mature Content, Editorial |
| Freepik CSV | Freepik | `;` separated: Filename, Title, Keywords, Prompt, Base-Model |
| Vecteezy CSV | Vecteezy | Filename, Title, Description, Keywords |
| Generic CSV | Any other site / your own records | Every field, plus video size and duration |
| JSON | Backups, scripts | Every field |
| JPGs with metadata (ZIP) | Dreamstime, 123RF, Depositphotos, Alamy, iStock, Pond5 photos... | Title, description and keywords written into the JPG as IPTC + XMP |

Each row also has **copy** links for sites that only have a web form.

## Use it
1. Double-click `Start generator.bat` (needs Python). It starts the local helper and opens http://127.0.0.1:8000. Keep its window open while you work. Opening `index.html` directly also works, except for NVIDIA and the local providers.
2. Pick a provider, click **get a key** next to the key box, and paste the key into the page.
3. Drop your files, click **Generate metadata**, edit anything you like (or **Redo** one row), then download the export for each site.

Tips: use the **Hint** box for the whole batch (for example "business roadmap infographic vector"). On the free Gemini tier keep parallel = 1 and delay 4-6 seconds. Each video costs as many images as the "Video frames" setting.

## Privacy
- Everything runs in your browser. Your API keys are stored only in your browser's localStorage.
- Only small preview images (max 1024 px, or a few 768 px video frames) are sent to the AI provider you choose. With Ollama or LM Studio nothing leaves your PC. Original files and videos are never uploaded.
- The ZIP export writes into copies of your JPGs. EXIF, colour profiles and Photoshop clipping paths are kept. Any existing XMP is replaced.

## Notes
- Adobe categories are forced to a valid number (1-21), and Shutterstock categories to names on their list.
- "Always add" keywords are placed after the AI's top 10, so they are never cut off by the keyword limit.
- Banned words match whole words only ("art" no longer removes "heart").
- Tick "Made with AI" for generative content: the AI writes a prompt for Freepik, and you set the generator name. Adobe's CSV has no AI column, so tick "Created using generative AI tools" on the Adobe upload page.
- Column names for Freepik and Vecteezy follow their contributor guides. Check them against the template in your dashboard before a big upload.
- Always review the generated metadata before uploading.

## License
MIT for this project. Ghostscript is a separate project licensed under AGPL. It is loaded from a CDN and not bundled here.
