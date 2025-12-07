"""
Python script to download Indonesian Debate Dataset audio files from Google Drive
Works on all platforms (Windows/Linux/Mac)

Usage:
    python download_audio.py
    python download_audio.py --output ./audio
    python download_audio.py --force  # Re-download even if exists

Requirements:
    pip install gdown
"""

import os
import argparse
import subprocess
import sys
from pathlib import Path

# Google Drive File IDs (extracted from folder)
# Link: https://drive.google.com/drive/folders/19uz6W_Bqf1WZmegxXXn0-zPDgVNeSYPf
GDRIVE_FILES = {
    "debate_0000.wav": "1OaShkToPB_cHNz_7wLMyuXaQKF4YJYAs",
    "debate_0001.wav": "1YQCwvuQ7n8bPjAZyVOLaPERkzRGnmWua",
    "debate_0002.wav": "1UBlfc0LO5G9WENlb8QsRKQNsooctgcHr",
    "debate_0003.wav": "1DArxVV4lSCc8AzDTlsmmuh0_jmPoyLFw",
    "debate_0004.wav": "1wnoX87yS72DKe1l19r0110CbRDsMyWXR",
    "debate_0005.wav": "1j2xVionzGedTOzsGQ6-84FqnMXDvUlZa",
    "debate_0006.wav": "15Lm_8fyUTL1zx-l7pMO_2wW2hmb82OD5",
    "debate_0007.wav": "1WsbPd8tuA6pCUkbtGb5hLer4_5SebpPB",
    "debate_0008.wav": "17fiM-MrKYYJzMQWszWqTMmvuKRkhITLO",
    "debate_0009.wav": "1qkA5Rl52KWDnY1RkSG4s_-exq7GJGpLw",
    "debate_0010.wav": "1AoMjHlYScmYXpceFBwWK0hQPI8SZDP_b",
    "debate_0011.wav": "1BF_hHMvAycCWxn1Izzv-7PMA5ROwitYC",
    "debate_0012.wav": "1fuyTCA8srlDxmzrYd1EDsPPh9AULv3z8",
    "debate_0013.wav": "1OrX9DMc4tN0Dz5RGk1HKmqcaqwV_DsLE",
    "debate_0014.wav": "1IqU8RXlBGUOs67p0lvtp0mW8CYi2-7fs",
    "debate_0015.wav": "1KUqZwakCUOO6CKsVd262_jFfzEi1JPWu",
    "debate_0016.wav": "1KKKVMnlJQ89MoE4X9FSKSmOAWsUbVz0u",
    "debate_0017.wav": "1WA7VPZrjM6soPUAiSPDn9u_nBhvosu5W",
    "debate_0018.wav": "1ntxChnI4w3kb7kmgyEQazl3JurYTYRT1",
    "debate_0019.wav": "1su8CznNZ2Ijx5W7YIv99yvMD42n9zD9Z",
    "debate_0020.wav": "1GUxzsmzO9na6IRwKDtLRYok03gtoiE34",
    "debate_0021.wav": "19EbRRGMu8FestzwpgVH_s3FGzAQSPzee",
    "debate_0022.wav": "1sEthyph1TOWGfmRmNH7dn4f6OPPaECt7",
    "debate_0023.wav": "1j__RQb9xjiDBh_RGwyJ7IdXTNoPf3Qsi",
    "debate_0024.wav": "115e-nryPj_x1vSsRICtf7DKKxqsNfLNj",
    "debate_0025.wav": "1KhmuvkPTGiOYREDExma3xK7FZC2ZxIc6",
    "debate_0026.wav": "1TIp8Pp5mLYh2XEc1rf4_8sFAG2GLlsMc",
    "debate_0027.wav": "1vIdkjH4GzKQRfzYe8nF1oIAm4SMyhGef",
    "debate_0028.wav": "1zZ1JihCsFPi3zHiFa0jCyqOEwA5805_F",
    "debate_0029.wav": "1-M0iNjCn8orzmNYUsJ84c6K6DNRefd5C",
    "debate_0030.wav": "1H9z91ZeDFerXSM0iig-d_yKvVd1vcL3s",
    "debate_0031.wav": "1s814pcQvfuqBmguWlIUrYVNwzaT8jvnH",
    "debate_0032.wav": "1PinQl-7eoBLSON7uza0qmuppcqtqtXNX",
    "debate_0033.wav": "1mTdoRZ95kT6UAZN37m6gnLEJEen3a2hK",
    "debate_0034.wav": "1iKHSHt-4rqkTtk1yBzJeFCtX1Ss46nhF",
    "debate_0035.wav": "1fMAOeJVucdifnmCcNpPspkJfVHhKlZ7D",
    "debate_0036.wav": "1rC5cQPT1DYddVFO4fQLb1Jcwzo-Ky4-x",
    "debate_0037.wav": "1L7FQKRc_7zdm1bb-YJmV7s8JKE_2Flsz",
    "debate_0038.wav": "1T_Dg7-R98WNOYfs9kSFa4O8Lc9QFKqFS",
    "debate_0039.wav": "1B8rGX_Utxen2LLfh5WdC3cfLa-kgjTte",
    "debate_0040.wav": "1t8sek6yQZQDV-o4twjxlE1edKe34dGww",
    "debate_0041.wav": "1_7fZKw53QBmZ4iiFjgDyobRpL5UqCSPo",
    "debate_0042.wav": "1gSSA7RW8ZlUSM-lFruhojmo8VDALXS9R",
    "debate_0043.wav": "1o8TrtMub1fBir0uGxNH-krb2vvsKX9kH",
    "debate_0044.wav": "1B4DGW7535cf9Z6KeLj2p5BcZdZxBiIfq",
    "debate_0045.wav": "1BkrTFuK4u0Ml-oVf70piGpy-EocV_Nl0",
    "debate_0046.wav": "18sTc0fgm0UnsTuoWh7bapjhJykZX_l1E",
    "debate_0047.wav": "1GSnUlmptpBJl96lQpiNZCme39JS23EI_",
    "debate_0048.wav": "1XYR69_pfZVoPnYreiNMEj-_HgQYyC0JD",
    "debate_0049.wav": "1R-xoTYtIb95vjp2gJvpBDkuSZ4hu4DiH",
}

# Expected files
EXPECTED_FILES = list(GDRIVE_FILES.keys())


def check_gdown_installed():
    """Check if gdown is installed, install if not"""
    try:
        import gdown
        return True
    except ImportError:
        print("📦 Installing gdown...")
        subprocess.check_call([sys.executable, "-m", "pip", "install", "gdown", "-q"])
        return True


def download_file(file_id, output_path, quiet=False):
    """Download a single file from Google Drive"""
    import gdown
    
    try:
        url = f"https://drive.google.com/uc?id={file_id}"
        gdown.download(url, str(output_path), quiet=quiet)
        return True
    except Exception as e:
        if not quiet:
            print(f"   ❌ Error: {str(e)}")
        return False


def download_all_files(output_dir, skip_existing=True):
    """Download all files individually"""
    output_path = Path(output_dir)
    output_path.mkdir(parents=True, exist_ok=True)
    
    stats = {"success": 0, "skipped": 0, "failed": 0}
    total = len(GDRIVE_FILES)
    
    for idx, (filename, file_id) in enumerate(GDRIVE_FILES.items(), 1):
        filepath = output_path / filename
        
        # Skip if exists
        if skip_existing and filepath.exists() and filepath.stat().st_size > 1000000:  # >1MB
            print(f"⏭️  [{idx:02d}/{total}] {filename} (already exists)")
            stats["skipped"] += 1
            continue
        
        print(f"📥 [{idx:02d}/{total}] Downloading {filename}...", end=" ", flush=True)
        
        if download_file(file_id, filepath, quiet=True):
            print("✅")
            stats["success"] += 1
        else:
            print("❌")
            stats["failed"] += 1
    
    return stats


def verify_downloads(output_dir):
    """Verify all expected files are present"""
    output_path = Path(output_dir)
    
    present = []
    missing = []
    
    for filename in EXPECTED_FILES:
        file_path = output_path / filename
        if file_path.exists() and file_path.stat().st_size > 1000000:  # >1MB
            present.append(filename)
        else:
            missing.append(filename)
    
    return present, missing


def main():
    parser = argparse.ArgumentParser(
        description='Download Indonesian Debate Dataset audio files from Google Drive'
    )
    parser.add_argument('--output', type=str, default='audio',
                        help='Output directory for audio files (default: audio)')
    parser.add_argument('--force', action='store_true',
                        help='Force re-download even if files exist')
    
    args = parser.parse_args()
    
    print("=" * 65)
    print("🎙️  Indonesian Debate Dataset - Audio Download")
    print("=" * 65)
    print(f"📊 Dataset Info:")
    print(f"   Total files: 50 WAV files")
    print(f"   Duration: ~30 minutes each (25 hours total)")
    print(f"   Size: ~55 MB each (~2.75 GB total)")
    print(f"   Split: 30 train, 10 dev, 10 test")
    print()
    print(f"📁 Destination: {Path(args.output).absolute()}")
    print("=" * 65)
    print()
    
    # Check/install gdown
    check_gdown_installed()
    
    # Download all files
    skip = not args.force
    stats = download_all_files(args.output, skip_existing=skip)
    
    # Summary
    print()
    print("=" * 65)
    print("📋 Download Summary")
    print("=" * 65)
    print(f"✅ Successfully downloaded: {stats['success']}")
    print(f"⏭️  Skipped (already exist): {stats['skipped']}")
    print(f"❌ Failed: {stats['failed']}")
    
    # Verify
    print()
    print("=" * 65)
    print("📋 Verification")
    print("=" * 65)
    
    present, missing = verify_downloads(args.output)
    
    print(f"✅ Files present: {len(present)}/50")
    
    if missing:
        print(f"❌ Files missing: {len(missing)}")
        if len(missing) <= 10:
            for f in missing:
                print(f"   - {f}")
        else:
            print(f"   First 5: {missing[:5]}")
    else:
        print("🎉 All files downloaded successfully!")
    
    print()
    print(f"📁 Location: {Path(args.output).absolute()}")
    print("=" * 65)
    
    # Usage hint
    if len(present) == 50:
        print()
        print("💡 Next steps:")
        print("   Train with pyannote.audio:")
        print("   >>> from pyannote.database import get_protocol")
        print("   >>> protocol = get_protocol('DebateIndonesianLarge.SpeakerDiarization.Default')")
        print()


if __name__ == "__main__":
    main()
