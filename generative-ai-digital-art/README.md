# 🎨 Generative AI for Digital Art — ERC-721 + EIP-2981 Royalties (Sepolia)

**What this is:** A cohesive portfolio project that blends **generative AI art workflows** with **Ethereum smart contracts** and **IPFS** storage.  
- Mock AI generator notebook (prompt-driven)  
- ERC‑721 contract with **EIP‑2981 royalties** (OpenZeppelin pattern)  
- Python **Pinata IPFS uploader** for images + JSON metadata  
- **Sepolia testnet–ready** Hardhat deployment + mint scripts  
- Includes **sample metadata** for immediate demo

---

## 📁 Structure
```
generative-ai-digital-art/
├─ ai_art/
│  ├─ generator_notebook.ipynb
│  ├─ prompt_sets/
│  │  ├─ surreal_continuity.json
│  │  └─ thematic_evolution.json
│  └─ generated_samples/           # add your images here
├─ blockchain/
│  ├─ contracts/ArtNFT.sol
│  ├─ scripts/deploy.ts
│  ├─ scripts/mint.ts
│  ├─ hardhat.config.ts
│  ├─ package.json
│  └─ tsconfig.json
├─ tools/ipfs_upload.py
├─ uploads/1.json                  # example local metadata
├─ .env.example
├─ requirements.txt
└─ README.md
```

## 🚀 Quickstart

### 1) Upload to IPFS (Pinata)
```bash
python -m venv .venv && source .venv/bin/activate
pip install -r requirements.txt
cp .env.example .env     # fill PINATA_JWT first
# place PNGs in ai_art/generated_samples before running:
python tools/ipfs_upload.py --images ai_art/generated_samples --name "MelOrchid AI" --description "AI-generated fine art by MelOrchid" --ext .png
```
Update `.env` with returned **BASE_TOKEN_URI** (ipfs://.../).

### 2) Deploy & Mint on Sepolia
```bash
cd blockchain
npm install
npx hardhat run scripts/deploy.ts --network sepolia

# then mint a token
NFT_ADDRESS=0xDeployedAddress MINT_TO=0xYourWallet MINT_TOKEN_ID=1 \
npx hardhat run scripts/mint.ts --network sepolia
```

MIT © 2025 Rhonda Melo / MelOrchid
