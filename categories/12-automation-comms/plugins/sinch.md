# 📦 `sinch`

- **التصنيف:** ⚡ [الأتمتة والرسائل وخدمة العملاء](../README.md) (`Automation, Messaging & Support`)
- **عدد المهارات:** 66
- **الحالة:** 📦 متاحة بالكتالوج

[← العودة للتصنيف](../README.md) | [الصفحة الرئيسية](../../../README.md) | [دليل الإضافات](../../../plugins/README.md)

## قائمة المهارات

| المهارة | الحالة | الوصف |
| :--- | :---: | :--- |
| **`sinch-10dlc`** | 📦 إضافة | Registers US 10DLC brands and campaigns with Sinch for A2P SMS messaging. Use when the user needs to register a brand, create a 10DLC campaign, check registration status, troubleshoot a 10DLC rejection, fix an EIN mismatch, upgrade from simplified to full registration, or qualify a campaign for US SMS sending on 10-digit long codes. Do NOT use for non-US messaging or toll-free/short code registration. |
| **`sinch-api-10dlc-brands`** | 📦 إضافة | List or create 10DLC brand registrations via Sinch (US A2P SMS) |
| **`sinch-api-10dlc-campaigns`** | 📦 إضافة | List or create 10DLC campaigns via Sinch (US A2P SMS) |
| **`sinch-api-batch-send`** | 📦 إضافة | Send a batch of messages to up to 1000 recipients via Sinch Batch API |
| **`sinch-api-batch-status`** | 📦 إضافة | Get status of a batch job or list batches via Sinch Batch API |
| **`sinch-api-contacts-list`** | 📦 إضافة | List or search contacts in Sinch Conversation API |
| **`sinch-api-fax-list`** | 📦 إضافة | List faxes (sent/received) via Sinch Fax API |
| **`sinch-api-fax-send`** | 📦 إضافة | Send a fax via Sinch Fax API |
| **`sinch-api-messages-list`** | 📦 إضافة | List or retrieve messages from Sinch Conversation API |
| **`sinch-api-messages-send`** | 📦 إضافة | Send a text message via Sinch Conversation API (SMS/RCS only) |
| **`sinch-api-messages-send-card`** | 📦 إضافة | Send an RCS rich card message via Sinch Conversation API |
| **`sinch-api-messages-send-carousel`** | 📦 إضافة | Send an RCS carousel (multiple cards) via Sinch Conversation API |
| **`sinch-api-messages-send-choice`** | 📦 إضافة | Send a choice/quick-reply message (buttons) via Sinch Conversation API |
| **`sinch-api-messages-send-location`** | 📦 إضافة | Send a location message via Sinch Conversation API |
| **`sinch-api-messages-send-media`** | 📦 إضافة | Send a media message (image, video, document) via Sinch Conversation API |
| **`sinch-api-numbers-lookup`** | 📦 إضافة | Look up phone number details (carrier, line type, etc.) via Sinch Number Lookup API |
| **`sinch-api-numbers-search`** | 📦 إضافة | Search available phone numbers to rent via Sinch Numbers API |
| **`sinch-api-provisioning-setup`** | 📦 إضافة | List or manage WhatsApp/RCS senders via Sinch Provisioning API |
| **`sinch-api-senders-list`** | 📦 إضافة | Interactive code generator for Sinch Numbers API |
| **`sinch-api-sip-trunks`** | 📦 إضافة | List or create SIP trunks via Sinch Elastic SIP Trunking API |
| **`sinch-api-templates-create`** | 📦 إضافة | Create a new message template via Sinch Template Management API (V2) |
| **`sinch-api-templates-delete`** | 📦 إضافة | Delete a message template via Sinch Template Management API (V2) |
| **`sinch-api-templates-list`** | 📦 إضافة | List message templates from Sinch Template Management API (V2) |
| **`sinch-api-verification-check`** | 📦 إضافة | Report verification code to complete phone verification (Sinch Verification API) |
| **`sinch-api-verification-start`** | 📦 إضافة | Start a phone verification (SMS, Flashcall, or Call) via Sinch Verification API |
| **`sinch-api-voice-callout`** | 📦 إضافة | Make an outbound voice call (TTS callout) via Sinch Voice API |
| **`sinch-api-voice-calls`** | 📦 إضافة | List or get active call information via Sinch Voice API |
| **`sinch-api-webhooks-create`** | 📦 إضافة | Create a new webhook for your Sinch Conversation app |
| **`sinch-api-webhooks-delete`** | 📦 إضافة | Delete a webhook from your Sinch Conversation app |
| **`sinch-api-webhooks-list`** | 📦 إضافة | List all webhooks configured for your Sinch Conversation app |
| **`sinch-api-webhooks-triggers`** | 📦 إضافة | Show available webhook trigger types for Sinch Conversation API |
| **`sinch-api-webhooks-update`** | 📦 إضافة | Update an existing webhook configuration |
| **`sinch-authentication`** | 📦 إضافة | Configures Sinch API credentials and authentication. Use when setting up OAuth2, Basic auth, application signing, or API keys for any Sinch product including Conversation API, Voice, Verification, Numbers, Fax, and Mailgun. Also use when troubleshooting 401 Unauthorized, 403 Forbidden, invalid signature, or credential errors against any Sinch API. For SDKs usage, see sinch-sdks. |
| **`sinch-cli`** | 📦 إضافة | Terminal commands for the Sinch CLI (`sinch`, npm `@sinch/cli`). Use whenever the user runs or asks about a `sinch` command: login, Functions init/dev/deploy/logs/status, phone numbers and porting, sending SMS/WhatsApp/RCS, placing calls and configuring voice services, fax, SIP trunks, secrets and templates. Runtime code is covered by sinch-functions-node and sinch-functions-dotnet. |
| **`sinch-config-auth`** | 📦 إضافة | Show Sinch API authentication setup guide for all products |
| **`sinch-conversation-api`** | 📦 إضافة | Sends and receives omnichannel messages via the Sinch Conversation API across SMS, MMS, RCS, WhatsApp, Viber, Facebook Messenger, Instagram, Telegram, KakaoTalk, LINE, and WeChat. Covers the API layer: apps, contacts, conversations, processing modes, message types, webhooks and callbacks, templates, batch sending, channel fallback, and transcoding. Use when building or modifying a Sinch messaging integration, handling inbound messages or delivery receipts via webhooks, sending multi-channel or batch messages, or managing Conversation API apps, contacts, and webhooks. Also covers the optional per-app add-ons: Consent Management (opt-in/opt-out keywords, consent lists, Primary/Secondary modes) and Smart Conversations (sentiment, NLU intents, image comprehension, PII masking, offensive content analysis, speech-to-text, and inbound message redaction). For channel-specific guidance, use the sinch-sms, sinch-mms, sinch-rcs, or sinch-whatsapp skills. |
| **`sinch-elastic-sip-trunking`** | 📦 إضافة | Provisions SIP trunks, endpoints, ACLs, credential lists, and phone numbers via the Sinch Elastic SIP Trunking REST API. Use when the user needs SIP connectivity, trunk provisioning, inbound/outbound PSTN voice routing, PBX integration, or SIP-to-PSTN bridging. |
| **`sinch-email-mailgun-inspect`** | 📦 إضافة | Inspect email content for quality and accessibility via Mailgun Inspect API |
| **`sinch-email-mailgun-optimize`** | 📦 إضافة | Check email deliverability and domain health via Mailgun Optimize (InboxReady) |
| **`sinch-email-mailgun-send`** | 📦 إضافة | Send an email via Mailgun (Sinch) API |
| **`sinch-email-mailgun-validate`** | 📦 إضافة | Validate an email address via Mailgun Validate API |
| **`sinch-email-mailjet-send`** | 📦 إضافة | Send an email via Mailjet (Sinch) API |
| **`sinch-fax-api`** | 📦 إضافة | Send and receive faxes programmatically with Sinch Fax API. Use when building fax workflows, fax-to-email delivery, sending PDFs by fax, checking fax status, managing fax services, configuring cover pages, receiving fax webhooks, or integrating fax into healthcare, legal, or financial applications. |
| **`sinch-functions`** | 📦 إضافة | Sinch Functions, the beta serverless platform for voice, SMS and conversation apps. Use for platform questions: what it is, how deployment works, choosing Node.js or C#, install and auth, FunctionContext, handlers, the Voice v2 call lifecycle and `call.*` events, voice services and `VOICE_SERVICE_ID`, and SVAML. Runtime code lives in sinch-functions-node and sinch-functions-dotnet. |
| **`sinch-functions-dotnet`** | 📦 إضافة | Write C#/.NET Sinch Functions with the `Sinch.Functions.Runtime` NuGet package. Use when writing or editing a function controller: answering and controlling calls with Voice API v2, IVR menus, placing, bridging or transferring calls, realtime AI voice agents, SMS/WhatsApp/RCS webhooks, custom HTTP endpoints, dependency injection, cache/storage/database and authorization. Run and deploy with the sinch-cli skill. |
| **`sinch-functions-node`** | 📦 إضافة | Write Node.js/TypeScript Sinch Functions with `@sinch/functions-runtime`. Use when writing or editing `function.ts`: answering and controlling calls with Voice API v2, IVR menus, placing or bridging calls, SMS/WhatsApp/RCS webhooks, custom HTTP endpoints, cache/storage/database, auth and `setup()` hooks. Run and deploy with the sinch-cli skill. |
| **`sinch-help`** | 📦 إضافة | Show overview of all Sinch commands available in this plugin |
| **`sinch-imported-numbers-hosting-orders`** | 📦 إضافة | Import, host, qualify, and text-enable phone numbers for Sinch SMS using the Imported Numbers and Hosting Orders API. Use when importing non-Sinch numbers as DCA, creating hosting orders, qualifying numbers for text-enablement, managing LOA workflows, or checking hosting order status. |
| **`sinch-in-app-calling`** | 📦 إضافة | Integrate Sinch In-App Voice and Video SDK for real-time calling in Android, iOS, or JavaScript apps. Use when the user mentions In-App Calling, VoIP integration, WebRTC with Sinch, app-to-phone calling, video calling, or building voice/video features in a mobile or web app. |
| **`sinch-mailgun`** | 📦 إضافة | Sends, receives, and tracks email via the Mailgun (Sinch) API. Use when the user wants to send email, manage domains, configure webhooks, query email events/logs, manage templates, handle suppressions (bounces, unsubscribes, complaints), set up inbound routes, manage mailing lists, DKIM keys, or IP warmup using Mailgun. |
| **`sinch-mailgun-inspect`** | 📦 إضافة | Checks email quality before sending via Mailgun Inspect API. Use when previewing emails across clients, checking accessibility (WCAG), validating links, validating images, or analyzing email HTML/CSS compatibility. |
| **`sinch-mailgun-optimize`** | 📦 إضافة | Monitors email deliverability via Mailgun Optimize (InboxReady) API. Use when the user wants to test inbox placement with seed lists, monitor IP or domain blocklists, track spam traps, check email health scores, review DMARC reports, or pull Google Postmaster or Microsoft SNDS data. Also use when emails are going to spam, sender reputation is dropping, inbox rate is declining, a domain needs warmup monitoring, an IP needs blocklist removal, or the user wants to set up email deliverability monitoring. |
| **`sinch-mailgun-validate`** | 📦 إضافة | Build with Mailgun Validate API for email verification and list hygiene. Use when validating email addresses, checking email deliverability, running bulk validation jobs, previewing list health, or cleaning an email list. |
| **`sinch-mms`** | 📦 إضافة | Sends MMS multimedia messages (images, video, audio, PDFs, vCards) via the MMS channel of the Sinch Conversation API. Available in the United States, Canada, and Australia only. Covers supported media types, file size limits, MMS channel properties, and transcoding behavior. Use when sending an MMS or picture message, sending media to US/CA/AU numbers over MMS, or debugging MMS media rejection and size issues. |
| **`sinch-number-lookup-api`** | 📦 إضافة | Looks up phone number details via Sinch Number Lookup API. Use when checking carrier, line type, porting status, SIM swap, VoIP detection, or reassigned number detection (RND) for fraud prevention or routing decisions. |
| **`sinch-number-order-api`** | 📦 إضافة | Guides the multi-step Number Order workflow for purchasing phone numbers with KYC compliance via the Sinch Numbers API. Use when buying, ordering, provisioning, or activating Sinch numbers in countries that require KYC registration, regulatory compliance, or identity verification. Triggers on "number order", "KYC", "number registration", "phone number purchase", or "number provisioning". |
| **`sinch-numbers-api`** | 📦 إضافة | Search, rent, manage, and release phone numbers with the Sinch Numbers API. Use when listing active numbers, searching available numbers, renting or releasing numbers, updating number configuration (SMS/voice/callback), managing emergency addresses, or checking available regions. |
| **`sinch-porting-api`** | 📦 إضافة | Port phone numbers from other carriers into Sinch with the Porting API. Automates port-in order creation, portability checks, order tracking, on-demand activation, and webhook notifications. Use when porting numbers, checking portability, creating port-in orders, tracking port status, activating ported numbers, uploading LOA documents, or configuring porting defaults. |
| **`sinch-provisioning-api`** | 📦 إضافة | Provisions and manages channel resources for Conversation API projects, including WhatsApp accounts/senders/templates, RCS senders, KakaoTalk senders/templates, webhooks, and bundles. Use when the user asks to onboard channels, configure provisioning webhooks, manage templates, orchestrate multi-service bundles, or automate channel setup. |
| **`sinch-rcs`** | 📦 إضافة | Sends RCS (Rich Communication Services) messages via the RCS channel of the Sinch Conversation API — rich cards, carousels, suggested replies and actions, media, location, and calendar actions, with automatic SMS fallback. Use when sending an RCS message, rich card, carousel, or suggested-action message; checking device RCS capability; configuring RCS-to-SMS fallback; provisioning an RCS agent; or sending typing indicators. |
| **`sinch-sdks`** | 📦 إضافة | Sinch SDK installation and client initialization for Node.js, Python, Java, and .NET. Use when installing a Sinch SDK, initializing SinchClient, setting up SDK credentials, configuring conversation region in SDK, or building a multi-product SDK client. For In-App Calling SDKs, see sinch-in-app-calling. |
| **`sinch-sms`** | 📦 إضافة | Sends and receives SMS text messages via the SMS channel of the Sinch Conversation API. Covers sender ID types (long code, short code, alphanumeric, toll-free, 10DLC), GSM 7-bit vs UCS-2 character encoding, concatenated multi-part messages, opt-out (STOP) handling, and SMS channel properties. Use when sending an SMS or text message, handling inbound SMS or STOP keywords, choosing or configuring an SMS sender ID, or debugging encoding and message-part issues. |
| **`sinch-verification-api`** | 📦 إضافة | Verify phone numbers via SMS, Flashcall, Phone Call, Data (seamless carrier-level), or WhatsApp with Sinch Verification API. Use when implementing user phone verification, OTP, two-factor authentication, or number ownership confirmation flows. |
| **`sinch-voice-api`** | 📦 إضافة | Build voice apps with the Sinch Voice API v1. Use for phone calls, text-to-speech (TTS), IVR menus, DTMF input, conference calling, call recording, call forwarding, answering machine detection (AMD), SIP routing, WebSocket audio streaming, and SVAML call control. Not for Voice API v2 (public preview); use the sinch-voice-api-v2 skill for that. |
| **`sinch-voice-api-v2`** | 📦 إضافة | Build programmable calling with the Sinch Voice API v2 (public preview). Use for creating outbound calls, handling Voice v2 webhooks, writing SVAML v2 call flows, IVR menus, bridging call legs, call recording, batch calling, connecting Voice Relay or raw audio streams to AI voice agents, and migrating Voice v1 call control to v2. Not for Voice API v1 callouts and ICE/ACE/PIE callbacks (use sinch-voice-api), the In-App Calling SDKs, or Elastic SIP Trunking. |
| **`sinch-whatsapp`** | 📦 إضافة | Sends WhatsApp Business messages via the WhatsApp channel of the Sinch Conversation API — text, media, interactive, and Meta-approved template messages. Covers the 24-hour customer service window, template approval, opt-in requirements, and media specifications. Use when sending a WhatsApp message or WhatsApp template, re-engaging users outside the 24-hour window, handling WhatsApp opt-ins, or debugging failed WhatsApp sends. |

## طريقة الاستعانة بها في المحادثة

```text
أريد الاستعانة بمهارات إضافة sinch ضمن تصنيف الأتمتة والرسائل وخدمة العملاء لمساعدتي في: [اكتب وصف مهمتك هنا]
```
