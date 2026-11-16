# 開始使用 Gemini 3 進行開發

Source: https://blog.google/intl/zh-tw/products/cloud/gemini-3-developers

# 開始使用 Gemini 3 進行開發

![透過 Gemini 3 建構任何東西](https://storage.googleapis.com/gweb-uniblog-publish-prod/images/StartBuildingwithGemini_Header.width-200.format-webp.webp) 

今天，我們隆重介紹 Gemini 3，這是我們迄今最聰明的模型，能協助你實現任何創意。Gemini 3 Pro 建立在最先進的推理能力之上 在各項主要的 AI 基準測試中的表現均帶來無與倫比的成果。它在程式編寫方面也超越了 2.5 Pro，同時精通代理工作流程 (agentic workflows) 和複雜的零樣本 (zero-shot) 任務。

Gemini 3 Pro 能完美融入現有的生產級代理與編碼工作流程，同時實現過去無法達成的新應用案例。預覽版現已透過 Google AI Studio 和針對企業的 Vertex AI 中的 [Gemini API](https://ai.google.dev/gemini-api/docs) 提供。針對 20 萬 (200k) Token 以下的提示 (Prompts)，定價為**輸入每百萬 Token 2 美元**，**輸出每百萬 Token 12 美元**（費率限制與完整定價細節請見[定價頁面](https://ai.google.dev/gemini-api/docs/pricing#gemini-3-pro-preview)）。此外，您也可以透過廣大生態系中您喜愛的開發者工具來使用它，或是在 Google AI Studio 中[免費使用](https://aistudio.google.com/prompts/new_chat?utm_source=the_keyword&utm_medium=blog&utm_campaign=g3-q4-25)（有受費率限制）。

### **代理編碼 (Agentic coding)**

開發者花在與 AI 協作開發軟體的時間越來越多。承襲 Gemini 2.5 Pro 的動能與各方回饋，Gemini 3 Pro 成為智慧的基礎，為代理編碼模型開啟全新的可能性。

Gemini 3 Pro 在 Terminal-Bench 2.0 獲得 54.2% 的分數；該測試目的是評估模型透過終端機操作電腦的工具使用能力。

![Gemini 3 與其他 AI 模型在 Terminal Bench 上的評測圖表](https://storage.googleapis.com/gweb-uniblog-publish-prod/images/gemini_3_eval_charts_terminal_be.width-1200.format-webp.webp) 

除了[Gemini CLI](https://geminicli.com/)、[Android Studio](https://developer.android.com/gemini-in-android) ，以及 Cursor、GitHub、JetBrains、Manus、Cline 等其他編碼產品外，你還可以在我們全新的代理開發平台 [Google Antigravity](http://antigravity.google/) 上，親身感受這個模型的強大威力。

### **Google Antigravity**

為了推進模型與 IDE 的協作方式，我們推出了 [Google Antigravity](http://antigravity.google/)，以展現 Gemini 3 的可能性。這是一個代理開發平台，讓開發者能透過管理工作區中的代理 (Agents) ，在更高的「任務導向」層級上進行操作，同時在核心保留熟悉的 AI IDE 體驗。

這一種開發方式更快速：你扮演架構師的角色，與在編輯器、終端機和瀏覽器中自主運作的智慧代理人協作。這些代理人能規劃並執行複雜的軟體任務，並透過詳細的產出物 (Artifacts) 與使用者溝通工作內容。這提升了開發的所有面向，從建構功能、使用者介面迭代、修復錯誤到研究與生成報告。歡迎造訪 [Google Antigravity 網站](http://antigravity.google/)免費下載公開預覽版，目前支援 MacOS、Windows 和 Linux。

### **Gemini API**

隨著 Gemini 3 的推出，我們發布了一個客戶端 Bash 工具，讓模型能夠提出 Shell 指令，作為代理工作流程的一部分，用於執行瀏覽本機檔案系統、驅動開發流程以及自動化系統操作等任務。我們將此工具與託管的伺服器端 Bash 工具搭配使用，以實現多語言程式碼生成和安全的原型製作。此功能目前已透過 Gemini API 開放給搶先體驗合作夥伴，並將很快全面開放。

此外，Gemini 既有的工具「[以 Google 搜尋建立基準](https://ai.google.dev/gemini-api/docs/google-search) (grounding)」和「[網址脈絡工具](https://ai.google.dev/gemini-api/docs/url-context)」現在可以與結構化輸出 structured outputs) 結合使用。這對於建構代理應用案例特別強大，因為這類案例通常涉及擷取和提取資料，然後將其輸出為特定格式，以供下游的代理任務使用。

### **Vibe coding**

Gemini 3 Pro 釋放了「vibe coding」的真正潛力——在這裡，自然語言是你唯一需要的語法。透過大幅改進複雜的指令遵循和深度工具使用的能力，模型只需一個提示詞 (prompt)，就能把高層次的想法轉化為完全互動式的應用程式。它能處理繁重工作，像是多步驟的規畫和生成經過驗證的程式碼，讓你專注於創意的願景，而由 Gemini 3 Pro 負責程式碼細節、更豐富的視覺效果，還有更深度的互動性。

Gemini 3 Pro 以 1487 Elo 的驚人高分榮登 WebDev Arena 排行榜榜首。

![顯示 WebDev Arena 排行榜得分為 1487 的圖片](https://storage.googleapis.com/gweb-uniblog-publish-prod/images/gemini_3_webdev_arena_leaderboar.width-1200.format-webp.webp) 

### Google AI Studio

無論是用單一提示詞建立遊戲、將沒有結構的語音筆記轉化成互動式登陸頁面，或是從餐巾紙上的草圖生成完整的應用程式，任何人都能透過 Gemini 3 讓創意成真。有了這個模型，我們將單一提示生成的能力推向了新高度，這表示你可以像在 Google AI Studio 中製作[這款復古遊戲](https://aistudio-preprod.corp.google.com/apps/drive/1sj8W_A8ex_H_ZE5QyemIRmJlJsi23V06?resourceKey=0-FWQVT9snf5VfvwxUEgO_Rg&showPreview=true&showAssistant=true)一樣，僅憑一個提示詞就從創意發想走向 AI 原生的應用程式。

我們打造 Google AI Studio 的目標，是讓它成為你從提示詞到 AI 原生應用程式的最快路徑。「[建構模式](https://ai.studio/build?utm_source=the_keyword&utm_medium=blog&utm_campaign=g3-q4-25) (Build mode)」讓你能比以往更快地加上 AI 功能，自動串接正確的模型和 API，而「[註解](https://x.com/GoogleAIStudio/status/1981375306423554490) (annotations)」等功能則能幫你快速、直覺的完成迭代。你今天就可以開始在 [Google AI Studio](https://aistudio.google.com/prompts/new_chat?model=gemini-3-pro-preview?utm_source=the_keyword&utm_medium=blog&utm_campaign=g3-q4-25) 中使用 Gemini 3 進行建構 。

## **多模態理解**

Gemini 3 是全球在複雜多模態理解方面最強大的模型，在針對複雜圖像推理的 MMMU-Pro 和針對影片理解的 Video MMMU 基準測試中的得分都創下新高。結合其智慧與 100 萬詞元 (token) 的脈絡窗口 (Context window)，開發者在建構關鍵的多模態應用案例時將能看到顯著的進步。為了讓你更能掌控延遲與成本，現在你可以在 Gemini API 中根據所需的視覺保真度，[設定視覺詞元](https://ai.google.dev/gemini-api/docs/gemini-3?thinking=dynamic#media_resolution)的使用量。

### **視覺推理**

Gemini 3 Pro 在文件理解方面領先業界，超越了簡單的 OCR (光學字元辨識)，能智慧地處理複雜的文件理解與推理。 你可以在我們的示範應用程式中看到模型的視覺理解、推理和編碼能力，它能在 Google AI Studio 中[讓任何想法成真](https://aistudio.google.com/app/apps/bundled/bring_any_idea_to_life?utm_source=the_keyword&utm_medium=blog&utm_campaign=g3-q4-25)。

### **空間推理**

模型改進的空間理解能力，也促成了具身推理 (embodied reasoning) 相關任務強大的效能，例如指向、軌跡預測和任務進程，開啟了自動駕駛車輛、XR 裝置和機器人等領域全新的應用案例。

模型的空間推理能力也驅動了對於桌面、行動裝置和作業系統畫面智慧的螢幕理解 (screen understanding)，為電腦使用代理 (computer use agents) 帶來顯著的效能提升。這個模型還能根據滑鼠移動和螢幕註釋理解使用者的動作意圖，開啟像這款 New Visual Computer 示範應用程式一樣的新穎體驗。

### **影片推理 (Video reasoning)**

Gemini 3 Pro 能透過高幀率理解捕捉快速動作，確保開發者絕不錯過快速移動場景中的關鍵時刻。除了速度之外，長脈絡召回 (long context recall) 的能力以外，還能綜合敘事，並精準定位數小時連續影片中的特定細節。

## **打造未來，從今天起**

Gemini 3 Pro 現已整合至許多開發者產品與工具裡，能無縫融入你現有的工作流程，並解鎖全新的編碼方式。

- **使用 Gemini API 建構：** 你可以透過 Google AI Studio 和 Vertex AI 立即將 Gemini 3 Pro 整合到你的應用程式中。為了支援模型更深層的推理能力，我們在 API 中引入了新的[思考層級](https://ai.google.dev/gemini-api/docs/gemini-3?thinking=high#thinking_level)和[模型解析度](https://ai.google.dev/gemini-api/docs/gemini-3?thinking=high#media_resolution)參數，以及對[思維特徵](https://ai.google.dev/gemini-api/docs/gemini-3?thinking=high#thought_signatures)更嚴格的驗證。這個更新對於在多輪對話中保留模型的思考鏈 (chain of thought) 來說非常重要。請參閱[開發者指南](https://ai.google.dev/gemini-api/docs/gemini-3)了解技術細節，並參考我們的[提示詞指南](http://ai.google.dev/gemini-api/docs/prompting-strategies#gemini-3)，學習如何使用 Gemini 3 Pro 進行建構。
- **體驗模型的代理能力：** 無論是為 Android 應用程式添加 AI 原生功能、透過 [Gemini CLI](https://geminicli.com/) 自動化工作流程，還是在 [Google Antigravity](http://antigravity.google/) 中管理自主代理團隊，Gemini 3 Pro 都能為複雜的代理架構提供所需的可靠性。
- **透過 Gemini 3 Pro 體驗 Vibe Code：**[Google AI Studio](https://aistudio.google.com/prompts/new_chat?utm_source=the_keyword&utm_medium=blog&utm_campaign=g3-q4-25) 是你讓任何創意成真的最快路徑。從[建構模式](https://aistudio.google.com/apps?utm_source=the_keyword&utm_medium=blog&utm_campaign=g3-q4-25)開始，只需一個提示即可生成功能齊全的應用程式。如果你需要一點靈感，點擊「好手氣 (I’m feeling lucky)」，讓 Gemini 3 Pro 同時包辦創意火花與程式碼實作。

軟體領域正在轉變。隨著 AI 改變了「誰來建構」以及「如何建構」，我們致力於滿足你的需求——為你提供工具，突破可能性的界限。

這只是 Gemini 3 時代的開始，我們迫不及待想看到你利用 Gemini 3 Pro 打造出的精彩作品！
