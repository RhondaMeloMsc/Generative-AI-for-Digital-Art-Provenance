🎨 Generative AI for Digital Art Provenance

A hybrid AI + blockchain framework for creating and verifying digital art authenticity.
This project demonstrates how generative AI, Ethereum smart contracts, and IPFS storage can establish verifiable provenance, royalties, and ownership tracking for digital artwork.

🧠 Overview

Generative AI for Digital Art Provenance bridges two worlds:

AI creation: mock prompt-driven image generation (extendable to Midjourney, Stable Diffusion, or custom models)

Blockchain verification: ERC-721 NFT standard + EIP-2981 royalty support

Cloud orchestration: deployable via Hardhat on the Sepolia testnet

Decentralized storage: IPFS integration through Pinata API

The result: a transparent system that records art creation and ownership in a tamper-proof ledger.

⚙️ Architecture
AI Art Generation  →  Metadata + Images  →  IPFS Upload (Pinata)
                                         ↓
                               Smart Contract Deployment
                                         ↓
                            Minting + Royalty Management

Components
Layer	Technology	Description
Generative AI	Python Notebook	Simulates prompt-based art generation
Storage	IPFS + Pinata	Hosts image & metadata files off-chain
Blockchain	Solidity (ERC-721 + EIP-2981)	Handles minting, royalties, ownership
Tooling	Hardhat + TypeScript	Deployment and testing framework
Automation	Python uploader script	Uploads images & metadata to IPFS
Network	Sepolia Testnet	Safe environment for demo deployment
🚀 Quickstart
1. Environment Setup
git clone <repo_url>
cd generative-ai-digital-art-provenance
python -m venv .venv && source .venv/bin/activate
pip install -r requirements.txt
npm install --prefix blockchain
cp .env.example .env


Add your Infura Sepolia RPC, testnet private key, and Pinata JWT to .env.

2. Upload Art + Metadata to IPFS
python tools/ipfs_upload.py \
  --images ai_art/generated_samples \
  --name "MelOrchid AI Series" \
  --description "AI-generated fine art by MelOrchid" \
  --ext .png


This returns IPFS CIDs for each file — paste your base CID into
BASE_TOKEN_URI=ipfs://<cid>/ in .env.

3. Deploy to Sepolia
cd blockchain
npx hardhat run scripts/deploy.ts --network sepolia

4. Mint a Token
NFT_ADDRESS=0xDeployedAddress \
MINT_TO=0xYourWallet \
MINT_TOKEN_ID=1 \
npx hardhat run scripts/mint.ts --network sepolia

💰 Royalty Mechanism (EIP-2981)

Default royalty set at deploy (e.g., 5%).

Updatable by owner.

Compliant with major NFT marketplaces (OpenSea, Rarible, etc.).

📂 Project Structure
ai_art/
 ├─ generator_notebook.ipynb
 ├─ prompt_sets/
 │   ├─ surreal_continuity.json
 │   └─ thematic_evolution.json
 └─ generated_samples/
blockchain/
 ├─ contracts/ArtNFT.sol
 ├─ scripts/deploy.ts
 ├─ scripts/mint.ts
 ├─ hardhat.config.ts
 └─ package.json
tools/
 └─ ipfs_upload.py
uploads/
 └─ 1.json

🧩 Customization Ideas

Integrate real AI image generation pipeline.

Extend royalty logic to multi-artist splits.

Add on-chain metadata verification or artist signature hashes.

Connect to a React gallery for live display and minting.

🪶 License

MIT License © {datetime.now().year} Rhonda Melo / MelOrchid
