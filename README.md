# Stock Metadata Generator

Free, browser-only tool that writes stock metadata (title, description, keywords, categories, flags) for **photos, illustrations, vectors and videos**, using your own **Gemini** (or Grok) API key. No server, no install, no GPU.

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
1. Open the GitHub Pages link of this repo (Settings > Pages), or open `index.html` through any static host.
2. Get a free Gemini key at https://aistudio.google.com and paste it into the page.
3. Drop your files, click **Generate metadata**, edit anything you like (or **Redo** one row), then download the export for each site.

Tips: use the **Hint** box for the whole batch (for example "business roadmap infographic vector"). On the free Gemini tier keep parallel = 1 and delay 4-6 seconds. Each video costs as many images as the "Video frames" setting.

## Privacy
- Everything runs in your browser. Your API key is stored only in your browser's localStorage.
- Only small preview images (max 1024 px, or a few 768 px video frames) are sent to Google Gemini (or xAI). Original files and videos are never uploaded.
- The ZIP export writes into copies of your JPGs. EXIF, colour profiles and Photoshop clipping paths are kept. Any existing XMP is replaced.

## Notes
- Grok (xAI) is included, but browsers may block direct calls to its API (CORS). Gemini is the reliable choice.
- Adobe categories are forced to a valid number (1-21), and Shutterstock categories to names on their list.
- "Always add" keywords are placed after the AI's top 10, so they are never cut off by the keyword limit.
- Banned words match whole words only ("art" no longer removes "heart").
- Tick "Made with AI" for generative content: the AI writes a prompt for Freepik, and you set the generator name. Adobe's CSV has no AI column, so tick "Created using generative AI tools" on the Adobe upload page.
- Column names for Freepik and Vecteezy follow their contributor guides. Check them against the template in your dashboard before a big upload.
- Always review the generated metadata before uploading.

## License
MIT for this project. Ghostscript is a separate project licensed under AGPL. It is loaded from a CDN and not bundled here.
