import os, json, argparse, pathlib
from dotenv import load_dotenv
import requests

PIN_FILE = "https://api.pinata.cloud/pinning/pinFileToIPFS"
PIN_JSON = "https://api.pinata.cloud/pinning/pinJSONToIPFS"

def pin_file(jwt: str, file_path: str) -> str:
    with open(file_path, "rb") as f:
        files = {"file": (os.path.basename(file_path), f)}
        headers = {"Authorization": f"Bearer {jwt}"}
        r = requests.post(PIN_FILE, files=files, headers=headers, timeout=60)
        r.raise_for_status()
        return r.json()["IpfsHash"]

def pin_json(jwt: str, payload: dict) -> str:
    headers = {"Authorization": f"Bearer {jwt}", "Content-Type": "application/json"}
    r = requests.post(PIN_JSON, json=payload, headers=headers, timeout=60)
    r.raise_for_status()
    return r.json()["IpfsHash"]

def main():
    load_dotenv()
    ap = argparse.ArgumentParser()
    ap.add_argument("--images", default="ai_art/generated_samples", help="directory of images to upload")
    ap.add_argument("--name", required=True)
    ap.add_argument("--description", required=True)
    ap.add_argument("--ext", default=".png")
    args = ap.parse_args()

    jwt = os.getenv("PINATA_JWT")
    if not jwt:
        raise SystemExit("Set PINATA_JWT in your .env")

    img_dir = pathlib.Path(args.images)
    imgs = sorted([p for p in img_dir.glob(f"*{args.ext}")])
    if not imgs:
        print("No images found in", img_dir, "with ext", args.ext)
        return

    mapping = {}
    for idx, p in enumerate(imgs, start=1):
        cid = pin_file(jwt, str(p))
        meta = {
            "name": f"{args.name} #{idx}",
            "description": args.description,
            "image": f"ipfs://{cid}",
            "attributes": [{"trait_type": "Series", "value": args.name}]
        }
        m_cid = pin_json(jwt, meta)
        mapping[f"{idx}.json"] = m_cid
        print("Pinned:", p.name, "→", cid, "| metadata →", m_cid)

    pathlib.Path("uploads").mkdir(parents=True, exist_ok=True)
    with open("uploads/metadata_mapping.json", "w", encoding="utf-8") as f:
        json.dump(mapping, f, indent=2)
    print("\nSaved uploads/metadata_mapping.json")
    print("Use BASE_TOKEN_URI=ipfs://<folder_cid>/ and tokenId.json pattern.")

if __name__ == "__main__":
    main()
