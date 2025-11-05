import { ethers } from "hardhat";
import * as dotenv from "dotenv";
dotenv.config();

async function main() {
  const addr = process.env.NFT_ADDRESS;
  const to = process.env.MINT_TO;
  const tokenId = Number(process.env.MINT_TOKEN_ID || "1");
  if (!addr || !to) throw new Error("Set NFT_ADDRESS and MINT_TO in env");

  const art = await ethers.getContractAt("ArtNFT", addr);
  const tx = await art.safeMint(to, tokenId);
  const rc = await tx.wait();
  console.log("Minted token", tokenId, "to", to, "tx:", rc?.hash);
}

main().catch((e) => { console.error(e); process.exit(1); });
