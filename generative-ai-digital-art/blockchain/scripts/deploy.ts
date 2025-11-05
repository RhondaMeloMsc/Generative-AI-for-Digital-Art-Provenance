import { ethers } from "hardhat";
import * as dotenv from "dotenv";
dotenv.config();

async function main() {
  const name = process.env.COLLECTION_NAME || "MelOrchid AI Art";
  const symbol = process.env.COLLECTION_SYMBOL || "MOAI";
  const base = process.env.BASE_TOKEN_URI || "";
  const royaltyReceiver = (process.env.ROYALTY_RECEIVER || "").trim() || ethers.ZeroAddress;
  const royaltyFee = Number(process.env.ROYALTY_FEE || "500");

  const Art = await ethers.getContractFactory("ArtNFT");
  const art = await Art.deploy(name, symbol, base, royaltyReceiver, royaltyFee);
  await art.waitForDeployment();
  console.log("ArtNFT deployed to:", await art.getAddress());
}

main().catch((e) => { console.error(e); process.exit(1); });
