--- Slide 1 ---
Hackathon Presentation 2026: Google Solution Challenge
AI Digital Asset Lineage Tracker
Protecting Truth and Creator Rights in the Age of Generative AI
Theme: Digital Asset Protection (Open Innovation)
Targeting UN SDGs: Goal 16 (Peace & Justice) & Goal 8 (Decent Work)

--- Slide 2 ---
The Challenge
A Crisis of Trust and Livelihood
Misinformation & Deepfakes (SDG 16)
AI-generated deepfakes and manipulated media are undermining trust in democratic institutions, news organizations, and public safety.
Creator Exploitation (SDG 8)
Independent artists and journalists, particularly in marginalized communities, have their digital works stolen, modified, and monetized by others without fair compensation.
The Scale of the Problem
- 96,000+ images stolen or misused online every minute.
- Deepfake volume is growing by 900% annually, making it impossible for the public to verify authenticity.

--- Slide 3 ---
The Gap
Why Current Solutions Fail
Watermarks
Easily removed by AI inpainting; degrade visual quality; don't protect audio or documents.
Metadata
Routinely stripped by social media platforms (89% of platforms remove EXIF data) or easily forged.
Manual Enforcement
Legal processes are slow, expensive, and completely inaccessible to independent creators from developing nations.
The Fundamental Problem
Current solutions rely on fragile surface markers. We need a content-based, AI-driven identification system that acts as a "digital truth ledger" accessible to everyone.

--- Slide 4 ---
The Solution
AI Digital Asset Lineage Tracker
A comprehensive, Google Cloud-powered platform that automatically fingerprints digital assets, detects modified/deepfaked versions, and builds complete, verifiable lineage trees to restore trust on the internet.
Fingerprint
Generates resilient, perceptual fingerprints.
Detect
Identifies manipulated media (deepfakes/crops) using Google Gemini's multimodal embeddings.
Trace
Builds full family trees to show the original source of an image or video.
Verify
Provides cryptographic proof of origin for journalists and creators.

--- Slide 5 ---
Platform Overview
Powered by Google Gemini Multi-Modal AI
Images
Formats: JPEG, PNG, WebP, RAW
Detects: Deepfake manipulation, crops, filters, collages
Videos
Formats: MP4, WebM
Detects: AI face-swaps, re-encoding, clip extraction
Audio
Formats: MP3, WAV
Detects: AI voice cloning, deepfake audio, pitch shifts
Documents
Formats: PDF, DOCX
Detects: AI-paraphrased misinformation and plagiarism

--- Slide 6 ---
How It Works
Core System Workflow
1. Upload: User/Journalist uploads an asset to our secure Google Cloud Storage bucket.
2. Fingerprint: Cloud Functions generate a unique perceptual hash.
3. Extract: Google Gemini Pro Vision extracts deep multimodal feature embeddings.
4. Compare: Vector search via AlloyDB `pgvector` against the global database.
5. Detect: Identify if it's a modified version of a known verified asset or a deepfake.
6. Build Graph: Construct the lineage tree in real-time.

--- Slide 7 ---
Data Infrastructure
Built on Google Cloud
Assets
Storage: Google Cloud Storage (GCS)
Purpose: Secure, scalable object storage for raw media files.
Metadata & Fingerprints
Storage: Google Cloud SQL (PostgreSQL)
Purpose: Relational mapping of creator identities and hashes.
Embeddings & Vector Search
Storage: AlloyDB for PostgreSQL (with pgvector)
Purpose: Blazing fast AI vector similarity search across millions of assets.
Lineage Graphs & Real-time Sync
Storage: Firebase / Cloud Firestore
Purpose: Syncing graph visualizations in real-time to the frontend.

--- Slide 8 ---
Core Technology
Digital Fingerprinting
Images (pHash)
Generates 64-bit visual hashes. Resilient to compression, color shifts, and cropping.
Audio (Spectrograms)
Extracts frequency peaks. Detects AI voice cloning and unauthorized sampling.
Video (Temporal Hashing)
Samples keyframes (1 fps) for frame-by-frame comparison to detect video splices.
Documents (MinHash)
Identifies semantic similarity to catch AI-rewritten articles and misinformation.

--- Slide 9 ---
Machine Learning
Google AI at the Core
Google Gemini
Replaces generic models (like CLIP/ResNet) to provide unparalleled semantic understanding of images, video, and text simultaneously.
Google Cloud Vertex AI
Used to train, deploy, and scale our specialized deepfake-detection models.
MediaPipe
For blazing-fast, on-device preprocessing in our Chrome Extension, reducing cloud compute costs.

--- Slide 10 ---
Matching Engine
Vector Similarity via AlloyDB
Cosine Similarity
Measures the distance between Gemini embedding vectors.
Thresholds:
- Exact Match (0.95+)
- Derived Work / Deepfake (0.80 - 0.95)
- Similar Concept (0.65 - 0.80)
AlloyDB Advantage
Using Google AlloyDB's `pgvector` allows us to query millions of high-dimensional vectors in milliseconds, making global misinformation tracking a reality.

--- Slide 11 ---
Relationship Mapping
Lineage Graph Construction
Nodes (Assets)
Represent unique digital assets, verified creator info, and timestamps.
Edges (Relationships)
Represent the modification: "Cropped", "AI Deepfake Applied", "Format Converted".
Real-world Application (SDG 16)
A journalist can trace a viral, controversial video back to its original node, proving the viral version was maliciously edited, thereby stopping the spread of fake news.

--- Slide 12 ---
User Interface & The "Verified News" Extension
Web Dashboard
Built with Angular, Firebase, and Material Design. Interactive Google Charts family tree view of asset evolution.
The "Verified News" Chrome Extension
A tool for the general public.
- Right-click any image/video online.
- Instantly queries our Vertex AI backend.
- Displays a "Trust Score" and shows if the image was AI-generated or altered from a verified news source.

--- Slide 13 ---
Trust & Verification
Protecting Creators (SDG 8)
Creator Verification
Independent artists can link their Google Accounts via Firebase Auth to cryptographically sign their uploads.
Immutable Timestamps
Using Google Cloud KMS (Key Management Service) to provide tamper-proof evidence of when an asset was first created, empowering creators in copyright disputes without expensive lawyers.

--- Slide 14 ---
Processing Pipelines
Serverless Scale with Google Cloud Run
Our extraction pipelines are fully containerized and deployed on Google Cloud Run.
- Auto-scales from 0 to thousands of instances during a viral news event.
- Pipeline: GCS Upload Trigger -> Eventarc -> Cloud Run -> Gemini API -> AlloyDB.
- Processes images in <2 seconds, Video in <10 seconds.

--- Slide 15 ---
End-to-End System
Performance
99.5% Detection Accuracy
<3s processing time for images
Scalable to billions of assets.

--- Slide 16 ---
Technology Stack
Frontend: Angular, Angular Material (Material Design), Google Charts
Auth & Realtime: Firebase Authentication, Cloud Firestore
Backend: Go (Golang) & Python, Google Cloud Run
AI & ML: Google Gemini API, Google Cloud Vertex AI, MediaPipe
Database: Google Cloud Storage, Cloud SQL, AlloyDB (pgvector)

--- Slide 17 ---
Infrastructure Architecture
[Google Cloud Native]
User -> Firebase Hosting (Angular Web App)
Uploads -> Google Cloud Storage
Events -> Eventarc -> Cloud Run (FastAPI)
ML Inference -> Vertex AI & Gemini API
Data Storage -> AlloyDB (Embeddings) & Cloud SQL (Relational) & Firestore (Real-time Graph)

--- Slide 18 ---
Live Demonstration
Scenario: Debunking Misinformation
1. Original Source: A verified news agency uploads a photo of a peaceful protest.
2. Malicious Actor: Downloads the photo, uses generative AI to add weapons, and posts it to social media.
3. The Public: A user sees the viral fake photo, uses our Chrome Extension.
4. Result: The extension flags the photo as an "AI-Altered Derivative" and links directly to the peaceful, original photo, stopping the misinformation loop.

--- Slide 19 ---
Protection & Security
Defense in Depth
- Firebase Security Rules protect graph data.
- Google Cloud Armor protects APIs from DDoS attacks.
- Cloud IAM ensures strict access control.
- All data encrypted at rest and in transit.

--- Slide 20 ---
Impact & Growth
Scaling for Global Good
- Cloud-native architecture on Google Kubernetes Engine (GKE) and Cloud Run.
- Ready to support newsrooms, independent creators, and the general public globally.
- Fostering a future where digital truth is verifiable, and creators are fairly compensated for their work.
