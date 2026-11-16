# 透過 Google Distributed Cloud，Gemini 現已能在地端與任何環境中運行

Source: https://blog.google/intl/zh-tw/products/cloud/run-gemini-anywhere-including-on-premises-with-google-distributed-cloud

# 透過 Google Distributed Cloud，Gemini 現已能在地端與任何環境中運行

今年初，我們承諾將透過 [Google Distributed Cloud（GDC）](https://cloud.google.com/distributed-cloud?hl=zh-TW)把 [Gemini 導入地端環境](https://cloud.google.com/blog/products/ai-machine-learning/run-gemini-and-ai-on-prem-with-google-distributed-cloud)。今天，我們很高興宣布，GDC 支援 Gemini 的功能已正式向客戶提供服務。

多年來，對於面臨嚴格資料安全和資料主權要求的企業和政府組織而言，始終存在著兩難抉擇：要採用現代化的 AI，或是保護其資料。如今，隨著我們宣布支援 Gemini 的 GDC 氣隙隔離方案正式上市，以及支援 Gemini 的 GDC 連網方案開放預覽，將 Google 最先進的模型直接帶入企業的資料中心後，這兩難情況將不再存在。

我們深受客戶初期回饋的鼓舞，包括新加坡戰略資訊通訊科技局（CSIT）、新加坡科技局（GovTech Singapore）、新加坡內政科技局（HTX）、KDDI 以及 Liquid C2 等客戶，都對於能透過 GDC 上的 Gemini 獲得生成式 AI 的優勢感到非常興奮。

**地端環境中的變革性 AI 能力**

Gemini 模型帶來了突破性的能力，可以處理龐大的情境脈絡資訊，並具備能夠理解文字、圖片、音訊和影片的原生多模態能力。這將在安全的基礎架構上，開創各種具高度影響力的應用案例：

- **開拓新市場並促進全球協作**：可立即消除跨國營運中的語言障礙，建立更緊密、更有效率的全球團隊。
- **加速決策制定**：透過運用 AI 自動摘要文件、分析情緒並從專有數據集（proprietary datasets）中提取洞察，協助你更快速的進行以數據驅動的決策。
- **提升員工效率和客戶滿意度**：開發智慧聊天機器人和虛擬助理，為客戶和員工提供即時、全天候的支援，並可以提升使用者滿意度。
- **加速開發速度**：使用 Gemini 自動生成程式碼、提供智慧程式碼建議及主動偵錯，可以協助加快高品質軟體的交付時間。
- **強化安全與合規**：運用由 AI 驅動的安全工具，自動過濾有害內容並確保符合所在產業政策，以保護你的使用者。

**隨處皆可部署的安全 AI 基礎架構**

要透過生成式 AI 創造商業價值，所需的不僅僅是模型。你需要一個完整的平台，其中包含可擴展的 AI 基礎架構、擁有最新基礎模型的模型庫、高效能的推論服務，以及 Agentspace 搜尋這類預建好的 AI 代理。GDC 提供端到端 AI 堆疊，將我們最新一代的 AI 基礎架構與 Gemini 模型的強大功能整合，能加速並強化你所有的 AI 工作負載。

![Google Distributed Cloud AI 堆疊圖](https://storage.googleapis.com/gweb-uniblog-publish-prod/images/TuYiGoogle_Distributed_Cloud_AI_.width-1200.format-webp.webp) 

唯有 Google 提供了當今所需、完整且端到端的平台，才能安全地交付這些變革性的能力：

- **可支援大規模的效能：**GDC 採用最新的 NVIDIA GPU 加速器，包括 NVIDIA Hopper 和 Blackwell GPUs。在客戶或合作夥伴的資料中心內提供一個全代管的 Gemini 端點，讓客戶擁有無縫式、零接觸的更新體驗。透過我們的 L7 負載平衡器和先進的機群管理功能，對 Gemini 端點進行自動負載平衡和自動化擴展，以維持高效能和高可用性。
- **安全與控制的基礎：**安全性始終是 Google Cloud 解決方案的核心要素，我們將透過稽核記錄和存取控制功能，提供客戶完全的透明度，讓客戶能夠監控進出其地端 AI 環境的所有資料流量，並符合嚴格的合規要求。該平台同時也支援 CPUs（採用 Intel TDX）和 GPUs（採用 NVIDIA 的機密運算）的機密運算，以保護敏感資料並防止被竄改或外洩。
- **為你的 AI 策略提供彈性和速度**：該平台支援多種業界領先的模型，包括 Gemini 2.5 Flash、Gemini 2.5 Pro、Vertex AI 特定任務模型（翻譯、光學字元辨識、語音轉文字和嵌入生成），以及 Google 的開源模型 Gemma。GDC 也提供代管的 VM 樣式（A3 & A4 VM）和 Kubernetes 叢集，讓客戶能夠部署任何開源或客製化的 AI 模型，以及符合其自身需求的自訂 AI 工作負載。此外，透過 Vertex AI 服務作為輔助，提供一個端到端的 AI 平台，包括代管的服務引擎、資料連接器、以及像 Agentspace 搜尋（預覽版）這類預建的 AI 代理，可在地端資料中提供統一的搜尋體驗。

**聽聽我們的客戶怎麼說**

新加坡戰略資訊通訊科技局（Centre for Strategic Infocomm Technologies, CSIT） 副執行長 Loh Chee Kin：「作為 GDC 的關鍵合作夥伴，我們參與了 GDC 氣隙隔離方案產品路線圖的制定與部署解決方案的驗證工作。我們很高興這個開創性的角色幫助我們增強了頂尖的技術實力，並建立一套經過驗證的部署藍圖，這將讓其他有類似需求的機構也能受益。而這一切的實現，歸功於 CSIT 與 Google Cloud 之間深度且具戰略性的合作。我們對 Gemini 在 GDC 上的推出感到非常興奮，並期待在此合作基礎上，為我們國家安全任務，開發並部署 AI 代理應用程式。」

新加坡科技局（Government Technology Agency of Singapore）首席執行官 Goh Wei Boon：「我們的首要任務之一是運用 AI 的潛力，同時確保我們的系統以及公民和企業所依賴的服務，都能保持安全。Google Cloud 透過多項計畫，展現了他們支持公部門敏捷且負責任地採用 AI 的堅定承諾。我們期待與 Google Cloud 更緊密地合作，為公共利益提供技術。」

新加坡內政科技局（Home Team Science and Technology Agency, HTX）人工智慧長 Ang Chee Wee：「在 Google Distributed Cloud 上部署 Gemini 的能力，將讓我們能夠串連自身的地端資料與最新的 AI 進展。Google Distributed Cloud 提供了一個安全、受管理的平台，讓我們能符合嚴格的資料落地和合規性要求下，同時利用 AI 進行創新。」

KDDI 行政主任暨業務平台事業部門主管丸田 徹（Toru Maruta）：「與 Google Cloud 的合作以及與 Google 領先的 Gemini 模型的整合，將為我們帶來頂尖的 AI 能力，滿足日本企業和消費者的特定效能需求，並解決資料在地化和法規遵循的要求。」

Liquid C2 執行長 Oswald Jumira：「資料安全和主權對我們的客戶至關重要。透過 Google Distributed Cloud 上的 Gemini，我們的 Liquid Cloud 和網路安全解決方案將能提供策略性價值，確保處於高度監管產業的客戶能夠駕馭 AI 的力量，同時握有其寶貴資料的掌控權。」

**Gemini 無所不在的時代已來臨**

在地端環境中無須妥協的 AI 時代，現已揭開序幕。若你希望將 Gemini 的強大功能導入你的地端環境，歡迎與我們的專家[預約策略諮詢](https://cloud.google.com/contact/form?hl=zh-TW)。

備註：GDC 支援 Gemini 的功能將分階段於不同國家推出，目前尚未於台灣推出。
