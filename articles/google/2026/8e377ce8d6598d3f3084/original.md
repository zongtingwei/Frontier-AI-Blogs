# 為所有企業擴展 Gemini 代理

Source: https://blog.google/intl/zh-tw/products/cloud/scaling-the-gemini-agent-for-every-business

# 為所有企業擴展 Gemini 代理

![為所有企業擴展 Gemini 代理](https://storage.googleapis.com/gweb-uniblog-publish-prod/images/Hero_gemini_agent.width-200.format-webp.webp) 

兩個月前在 [Gemini at Work](https://blog.google/intl/zh-tw/products/cloud/google-cloud-gemini/) 大會上，我們推出了 **Gemini 代理（Gemini agent）**，作為專為工作打造的單一通用代理。你只需要賦予代理目標，不必給出逐步指令；只要在單一提示視窗中，它就能結合你的業務脈絡、記憶與可重複使用的技能，跨研究、分析、程式碼與媒體完成多步驟工作。

即日起，我們正式向全球各種規模的組織開放 Gemini 代理，從小型企業到大型全球企業皆能使用，並同步推出多項擴充功能。它專為 Gemini 4 Neon 最佳化，並可直接在 Google Workspace 中使用，同時結合稱為「minis」的專業協作代理、更豐富的多模型選擇、內建的安全治理機制，以及簡便的自助式開通（Self-Serve Onboarding）流程。Sundar 也在他的[部落格文章](https://blog.google/company-news/inside-google/message-ceo/gemini-agent-expansion)中，分享更多關於我們全公司的策略方向。

自 10 月以來，各種規模的搶先體驗客戶皆已將 Gemini 代理導入日常實際營運中。從 **AirAsia Next**、[**勤業眾信**](https://youtu.be/PRE8C4mn2xA?si=6w8h_BT3PrwSiA62)與 [**Pyl.Tech**](https://youtu.be/CPsZHwyMAeE) 等跨國企業，到精實團隊（lean teams）與創意代理商如 **comethru** 與 **Inveniv**。

客戶提供了明確的回饋：Gemini 代理徹底改變他們的工作方式。

## **橫跨所有工作場景、隨處皆可呼叫的單一通用代理**

工作專用的代理不能封閉在單一資訊孤島內，你更不該為了完成工作而在不同工具間來回切換，或跨應用程式複製草稿。我們設計 Gemini 代理的目的，是要讓你無論身處哪一個工作介面，都能直接與它互動，並由串接你現有系統的連線能力，以及單一且連續的雲端記憶與技能組合提供支援。

- **橫跨所有介面呼叫同一個代理**：透過 Gemini 代理，你的情境脈絡、記憶與技能都會在所有介面上保持同步。你可以在網頁版啟動一項工作目標，在行動裝置（iOS 與 Android）上追蹤進度、從命令列介面（Command Line Interface，CLI）觸發開發與維運工作流程，並直接在 Google Workspace、Slack 與其他日常工具中接續處理同一項任務。
- **持續運作的雲端執行能力**：Gemini 代理會在雲端持續運作，而非受限於單一瀏覽器分頁。你可以指派多步驟目標或排程週期性任務，接著直接闔上筆電，之後從任何裝置或管道回來，都能查看已完成的工作成果。
- **橫跨技術堆疊的開放式互通性**：你無須統一使用單一生產力套件。透過原生整合與開放式模型脈絡協定（Model Context Protocol，MCP）標準，團隊能使用 Gemini 在 BigQuery、Google Workspace、Jira、Microsoft 365、SharePoint、Teams、Salesforce、ServiceNow 與 Slack 等多種工具之間，編排受治理的多步驟任務。
- **可重複使用的組織技能：**你的團隊可以使用自然語言，將任何經過驗證的多步驟流程轉化為共享技能。一旦發布至受治理的目錄中，組織內的同事就能在自己既有的權限範圍內，安全地執行該項技能。

## **透過專業協作代理 minis 擴展執行力**

加速個人任務只是第一步。在多數企業內部，執行速度往往卡在人員與系統之間的交接環節，從客戶導入、供應商建檔，到每週業務進度核對與上市準備皆是如此。

除了你的 Gemini 代理外，現在你還能建立稱為「minis」的專業代理。你只需使用自然語言指揮它們，像是指派常態性職責、給予回饋，並隨著工作流程演進教導它們可重複使用的技能。由於個人工作與團隊協作具有不同的身分驗證與存取權限需求，因此 minis 提供兩種運作形式：

- **擴展個人工作量能的「個人 minis（Personal minis）」**：個人 minis 會作為你個人 Gemini 代理的專屬延伸。它們會代表你執行任務、僅能存取你授權的系統與資料，並且只與你本人互動。現在，你能夠將複雜的專案拆解為多個平行工作流，並將常態性任務委派至已串接的各項工具中。
- **專為共享工作打造的「團隊 minis（Team minis）」**：團隊 minis 是專為團隊協作所打造，並且會在共享的工作流程中持續運作。他們能及早標示工作阻礙、準備下一步行動，並從團隊回饋與共享技能中學習。由於團隊 mini 服務的對象是整個團隊並扮演協作同事角色，它會獲得經過驗證的專屬企業身分，且預設對私人信件、對話或檔案採取「零存取權（zero default access）」設定。它會擁有專屬的電子郵件地址（例如 name@agents.yourcompany.com）與 Workspace 帳戶，以便跨團隊協同作業，且僅能查看你明確與它共享的特定資料夾、討論串和 Chat 空間。

個人與團隊 minis 皆繼承與你的 Gemini 代理相同的安全與治理控管機制，各自擁有獨特的身分，且所有操作皆可完整稽核。每個 mini 都具備清楚可見的代理徽章、指定的真人擁有者、在代理登錄中的即時追蹤記錄、限定範圍的最小權限存取控制，以及在執行敏感操作前的真人核准檢查點。個人與團隊 minis 現已推出預覽版，並將於未來 10 天內陸續開放。

## **透過 Gemini 代理重新定義 Google Workspace 體驗**

Gemini 代理可直接在 Google Workspace 中使用，並透過 [Workspace Intelligence](https://workspace.google.com/intelligence) 連結脈絡，讓團隊能透過單一共享雲端記憶的支援下，在各項工作流程中無縫協作。它已深度整合至你的 Gmail、Chat、Google 文件、簡報等 Google Workspace 應用程式中：

- **從 Gmail 的 AI 收件匣一鍵委派多步驟任務**：當收到緊急的客戶郵件時，AI 收件匣會將其置頂顯示。只需點擊一下，就能將任務交由 Gemini 處理，從雲端硬碟調出最新的專案時程，並預先擬好符合情境脈絡的回信草稿供你核准。你也可以用同樣方式委派更繁重的工作流程，例如將供應商往來郵件彙整至試算表的預算追蹤表、將專案信件轉化為簡報的高階主管摘要，或是在休假結束後協助排定收件匣郵件的優先順序。

- **在真人核准下協調複雜的外部排程**：在 Chat 中向 Gemini 下達指令：「安排下週的客戶拜訪，邀請固定班底加上那位新的供應商聯絡人。」Gemini 就能從過往的郵件討論串與會議紀錄中找出正確人選、草擬聯繫信件，並在從你的 Gmail 寄出前先暫停等待你核准；接著它還能追蹤各方回覆、找出所有人都能配合的時間，並在正式寄出會議邀請前再次向你確認。

- **在 Google Chat 與 Google 文件中與 mini 代理協同作業**：即時看見隊友的游標移動、留言與編輯內容，一直是 Google Workspace 的標誌性體驗，而 Gemini 代理則將 AI 帶上同一個協作畫布。在 Google Chat 空間中，只需 @標記團隊 mini 代理，即可請它草擬檢查清單、分類問題、回答疑問，並在討論串中直接發布完成的檔案。在 Google 文件中，只要反白標示文字並在留言中 @標記團隊 mini，就能看見它以經過驗證且完整記錄於版本記錄中的身分，直接提出編輯建議並在邊欄回覆留言。

欲進一步了解我們如何重新定義 Workspace 體驗，請參閱 [Google Workspace 官方部落格](https://workspace.google.com/blog/product-announcements/introducing-the-gemini-agent-and-minis-in-google-workspace)。

## **簡單好上手：專為團隊與小型企業做好準備**

將 Gemini 代理投入工作，並不需要浩大的企業 IT 遷移工程、自訂中介軟體，也不必配置專門的 AI 工程團隊。小型企業、代理商與精實團隊只需幾分鐘就能完成註冊、串接日常仰賴的工具，並在第一天就開始委派實際的多步驟任務：

- **在 Google Workspace Business 中立即啟用**：新加入的 Google Workspace Business 客戶無需額外部署或加購附加方案，即可直接使用內建於 Workspace 應用程式中的 Gemini 代理。
- **適合任何團隊的自助式方案**：使用任何生產力技術堆疊的機構，都能直接上網註冊 Team Standard 方案（提供最多 5 個授權席位 30 天免費試用）或 Team Premium 方案（為進階使用者與開發人員提供 5 倍使用額度）。隨著團隊規模成長，Enterprise 與即用即付（Pay-as-you-go）方案也能在相同的基礎架構上無縫擴充。
- **讓小型團隊戰力倍增的免程式碼（No-code）技能**：任何人都能將週期性任務自動化，只需透過自然語言描述工作流程即可。現在，使用者可以將更新提案簡報或統籌預算等重複執行的流程，直接儲存為可重複使用的技能或個人 mini 代理。

許多中小型團隊，例如 Notino、comethru、Inveniv 等，已經開始將 Gemini 代理投入日常工作。關於他們的反饋，請參閱 [Thomas Kurian 的英文部落格文章](https://cloud.google.com/blog/products/ai-machine-learning/whats-new-gemini-agent)。

## **多模型選擇：專為 Gemini 4 Neon 最佳化，為開放選擇而生**

Gemini 代理從底層架構便是專為 Gemini 4 Neon 所打造，這是我們為深度推理、複雜知識型工作與多步驟執行提供前沿級智慧的模型。外部企業對 Gemini 4 Neon 的需求正迅速攀升，在 [Google Cloud](https://cloud.google.com/blog/products/ai-machine-learning/gemini-4-hydrogen-and-gemini-4-neon-on-google-cloud?e=48754805) 上線的前四天內，Gemini 4 Hydrogen 與 Gemini 4 Neon 的初期使用量已超過當初 Gemini 3 Pro 的兩倍以上<sup>1</sup>。

與此同時，沒有任何單一基礎模型能完美適應所有企業工作負載。你的任務涵蓋深度推理、軟體工程、多模態生成與大量自動化作業，每項任務對延遲時間與成本的取捨各不相同。然而，你的組織不可能每當領先模型更迭時，就得重新管理零散的供應商合約並重複建置安全邊界。Gemini 代理也能與第三方模型協同運作，無論你選擇哪一款模型，都能在同一個平台上統一操作。

多模型調度管理（orchestration）的核心在於實現智慧運算的成本最佳化。透過為工作流程的每個步驟精準配對最合適的模型，即使底層模型不斷演進，你的業務脈絡、技能與治理控管依然能保持完整一致。

全面上線後，Google Cloud 將是唯一能在單一、統一的企業級 AI 平台與安全邊界內，同時提供三大領先閉源大型語言模型（LLM）的超大規模雲端服務商，並可由管理員自主控管是否啟用外部模型：

- **專為 Gemini 4 Neon 最佳化並具備動態路由**：Gemini 代理針對 Gemini 4 Neon 的前沿推理與多步驟綜合分析能力進行了特別調校，同時能跨 Gemini 4 Argon 與 Gemini 4 Hydrogen 進行動態路由。日常高數量的例行步驟會交由快速、低成本的模型處理，而複雜的綜合分析則會自動路由至前沿推理模型。
- **單一安全邊界內的第三方模型**：你的管理員即日起可在 Google Cloud 上選擇啟用 Anthropic Claude Opus 5.5 與 Claude Sonnet 5.5，而 [OpenAI 模型](https://blog.google/intl/zh-tw/products/cloud/google_cloud_brings_openai_models_to_customers/)也將於下週在 Gemini 代理中推出預覽版，並於未來幾週內擴大開放。此外，透過 Model Garden，你的團隊還能存取超過 200 個基礎模型，並根據企業自有資料進行客製化與部署。
- **全技術堆疊的單位經濟效益**：當團隊承接更多任務時，並不代表 AI 支出也必須等比例增加。Google 同時是前沿 AI 實驗室（frontier AI lab）與企業級雲端平台，正因為我們將 AI 基礎設施與多模態 Gemini 4 模型及代理執行階段（Runtime）共同設計，我們能針對「每項完成結果的成本」進行最佳化，而非僅看單純的每 Token 價格。

## **讓代理連結受信任的企業資料**

具備模型智慧固然必要，但若無法連結受信任的營運與分析資料，仍不足以應付實際營運需求。多數企業資料分散在營運資料庫、分析資料倉儲、SaaS 應用程式與多個雲端平台中。如果在代理進行推理前必須先複製這些資料，不僅會增加延遲、衍生重複的治理風險，更會帶來難以預測的資料傳出（egress）費用。

為此，我們打造了 Agentic Data Cloud，讓 Gemini 代理能直接在資料所在地發揮價值：

- **以 Knowledge Catalog 作為語意脈絡層**：這項功能現已於預覽版中在 Gemini 代理內預設啟用。Knowledge Catalog 能為每項任務提供經過驗證的業務定義、中繼資料（Metadata）與資料歷程（Lineage），同時嚴格控管僅能存取獲授權的資料紀錄。根據我們的內部基準測試，連結 Knowledge Catalog 的代理，不僅準確度提升近 4 倍、延遲降低達 33%，詞元消耗量更減少高達 75%，在提升精準度的同時，大幅降低每項任務成果的實際成本。
- **零資料移轉的無邊界湖倉（Borderless Lakehouse）**：不同於綁定單一雲端供應商儲存空間和身分與存取權管理（IAM）的脈絡層，我們的無邊界湖倉能直接在資料所在地啟用橫跨 BigQuery、營運資料庫、SaaS 應用程式，以及 Amazon Web Services（AWS）與 Microsoft Azure 等外部雲端的企業資料。你無需搬移任何資料、可避免單一雲端綁定，也不必支付跨雲端的變動資料傳出費用。
- **跨 Databricks 與 Snowflake 的就地查詢**：即日起以預覽版形式推出，你的團隊可以直接在 Gemini 代理中使用自然語言查詢 Databricks 與 Snowflake 中的資料，無需複製資料表或重新建置存取控制。

## **將代理安全防護與治理內建於架構設計**

企業代理能否規模化導入正式環境，取決於兩大關鍵：治理與成本。你不能單靠提示詞指令來保護受監管資料、落實權責劃分或控管資源消耗；治理機制必須直接內建於底層架構中。

每位企業資安長（CISO）在核准大規模部署代理前，都會提出四個核心問題：這個代理是誰？它獲准執行哪些操作？它實際做了什麼？有哪些資料是它絕對不能接觸的？

我們在工程設計上讓 Gemini 代理解答這些問題：

- **統一的管理控制台與成本可視性：**今天，我們推出專屬的管理控制台，讓你的 IT 與資安團隊能透過單一即時控制平面（Control Plane）治理每一個代理，而不僅限於個人使用者的工作階段。管理員只需針對代理行為、資料存取、法規遵循與網路資料傳出設定一次政策，便能從同一個控制台即時檢視、管理或封鎖任何代理、擁有者、連接器、技能與外掛程式（plugin），同時控管模型可用性並即時監控使用量與支出。
- **與 Google Cloud Identity 及 Microsoft Entra ID 的原生身分整合：**企業應該從現有管理員工的目錄服務中直接管理代理。透過與 Google Cloud Identity 及 Microsoft Entra ID 的原生整合（同時支援 Okta 身分聯盟），個人與團隊 minis 皆可透過各自專屬身分受到治理。你的個人 Gemini 代理和個人 minis 皆可與這兩套目錄服務原生協同運作，將權限嚴格限定於每位員工既有的存取範圍內，並採用專為避免暴露機密資料或超越使用者權限所設計的短效權杖（short-lived tokens）。團隊 minis 在推出時，也會於 Google Cloud Identity 中原生獲得專屬的 Google Workspace 帳戶與經加密驗證的企業身分，而針對團隊 minis 的 Microsoft Entra ID 原生支援也將於近期推出。
- **暫時性隔離沙箱與執行階段防禦：**每項代理任務都會在專為該作業全新配置暫時且無特權的微型虛擬機器（micro-VM）沙箱中運作，將程式碼執行和檔案存取從你的企業網路中隔離。為了跟上機器的速度，Agent Gateway 會在模型外部運作，作為把關對外工具呼叫的 AI 網路防火牆和自動化守護層。與此同時，[Model Armor](https://services.google.com/fh/files/misc/securing_your_ai_advantage_a_guide_to_google_clouds_model_armor.pdf) 會持續篩檢輸入與輸出內容，以防範提示詞注入（prompt injection）與資料外洩，並搭配確定性的核准檢查點，在執行敏感操作前嚴格把關。
- **不可竄改的可稽核性與資料主權：**每一次工具呼叫與操作都會完整記錄，並直接歸屬至該代理身分，確保完整的可稽核性。你的企業資料、提示詞與脈絡皆為機構私有，絕不會被用於訓練或微調 Google 的基礎模型。

企業版 Gemini（Gemini for business）為每位員工配備了橫跨日常工具與企業資料的通用代理，而其底層則是由開放式的代理平台所驅動，讓技術團隊能建置並執行自訂代理。欲了解更多資訊，歡迎[閱讀](https://cloud.google.com/blog/products/ai-machine-learning/sharing-the-latest-updates-in-gemini-this-month)我們最新推出的安全性、治理與成本管理控制功能詳情。

圖片說明：透過單一統一的管理控制台，全面治理每個代理、連接器、技能、模型與支出明細。

![圖片說明：透過單一統一的管理控制台，全面治理每個代理、連接器、技能、模型與支出明細。](https://storage.googleapis.com/gweb-uniblog-publish-prod/images/1_uycnKi1.width-1200.format-webp.webp) 

## **擴展開放式合作夥伴生態系**

要打造一個規模化的代理式企業（agentic enterprise），需要一個經過認證的生態系，讓產業專業知識與合作夥伴系統能在同一個治理模型下運作。除了我們針對金融服務、政府機關、醫療照護與法律產業推出的專屬解決方案外，我們也正在將 Gemini 代理擴展至你的團隊日常運作的核心紀錄系統中：

- **擴大與 Salesforce 的策略合作夥伴關係：**今天，我們宣布擴大與 Salesforce 的策略合作夥伴關係。將 Salesforce 整合至 Gemini，讓企業版 Gemini 能夠存取即時的 Salesforce 資料、工作流程及預先建構的銷售技能；此外，Slack 與 Gemini 也更加深入整合、Tableau 的功能也同步更新，而在整個過程中，各個平台皆能完整保留原有的安全性與治理設定。
- **超過 20 款基於開放標準並通過驗證的合作夥伴外掛程式：**我們不依賴未經審查的消費級外掛程式，而是在首波企業目錄中，將模型脈絡協定連接器和通過 Google 驗證、由合作夥伴打造的技能相結合，涵蓋專案管理、資料、開發人員與營運工作流程。首波合作夥伴包括 **Adobe、Airtable、Atlassian、Box、Datadog、Dun & Bradstreet、GitHub、HubSpot、Linear、Lovable、monday.com、MongoDB、Neo4j、Oracle、Pendo、Quantum Metric、S&P Global、ServiceNow、Slack、Smartsheet、Stripe、Supermetrics、Workday、Zendesk 和 ZoomInfo**。每個外掛程式都會直接繼承你的企業身分、安全性與治理政策，不需要額外自訂中介軟體或資料遷移。歡迎進一步了解我們的[合作夥伴外掛程式與超過 300 個 MCP 連接器](https://cloud.google.com/blog/topics/partners/introducing-partner-plugins?e=48754805)。

![圖片說明：合作夥伴 logo](https://storage.googleapis.com/gweb-uniblog-publish-prod/images/logo_rAFty7p.width-1200.format-webp.webp) 

## **全球分階段推出**

自 12 月 9 日起，Gemini 代理將透過網頁版與行動裝置版展開全球分階段推出，原生桌面版應用程式也將於近期登場。規模化導入代理是一場組織與技術的雙重轉型，透過分階段開放的方式，讓我們能在你的企業控管機制下，協助你的團隊順利完成導入。

**Google Workspace 客戶：**即日起，新加入的自助式 Google Workspace 客戶可開始使用 Gemini 代理，既有客戶也將於未來幾週內陸續在自己的帳戶中看到此功能。既有企業組織也可以報名參加 [Gemini Beta 計畫](https://knowledge.workspace.google.com/p/gemini-agent-beta)，以搶先取得存取權限。

**自助式團隊（Self-serve teams）方案：**為了讓小型團隊也能輕鬆導入 Gemini，我們今天也同步推出了 Team Standard（提供最多 5 個授權席位 30 天的免費試用）和 Team Premium（為進階使用者與開發人員提供高達 5 倍的使用額度）兩款方案。這些方案不僅是小型企業的理想選擇，也適合使用 Workspace 以外的電子郵件或生產力工具的團隊。歡迎直接[線上](https://enterprise.gemini.google.com/signup/gemini_team)註冊體驗。

**大型企業客戶：**Google Workspace 與 Google Cloud 的大型企業客戶，可以和各自的客戶服務團隊合作，在組織內部逐步部署 Gemini 代理；此外，針對受監管產業所設計的進階資料落地與法規遵循控制功能，亦將於 2027 年初陸續擴充。

## **我們對你的承諾**

無論你是剛開始使用 Google Workspace 的五人規模創意代理商，還是跨多雲運作的全球大型企業，我們都會堅定秉持三項承諾：

1. **消除架構複雜度：**你將獲得單一通用代理，以及橫跨模型、資料與應用程式的單一開放平台，讓你的團隊不必自行拼湊零散的單點工具。
2. **融入你現有的工作場域：**你能直接享有跨 Google Workspace、Microsoft 365、Salesforce、ServiceNow、Slack，以及既有多雲資料環境的開放式互通性，無需強制搬遷系統或擔心供應商綁定。
3. **你的資料和建置成果完全歸你所有：**每個 AI 代理都在你的身分驗證、權限控管與治理邊界內運作。你的企業資料不會被用於訓練或微調 Google 的基礎模型。

這套架構已經過實證，我們的全球合作夥伴生態系也正持續擴大，而 Gemini 代理已經準備好為你的企業組織效力。我們誠摯邀請各行各業的技術與商業領袖，一同探索 Gemini 如何為你最關鍵的工作流程帶來轉型。

更多內容與客戶案例，請參閱 [Thomas Kurian 的英文部落格文章](https://cloud.google.com/blog/products/ai-machine-learning/whats-new-gemini-agent)。

<sup>1.</sup>根據各模型發布後前四個完整天數的 Google Cloud 使用量，並與 Gemini 3 Pro 發布後同期四天的數據相比：Gemini 4 Neon 的初期 token 用量達 2.8 倍，其中 80% 的請求啟用了工具；Gemini 4 Hydrogen 的初期 token 用量達 2.37 倍，其中 75% 的請求啟用了工具。
