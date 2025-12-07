#!/bin/bash

# Script to download Indonesian Debate Dataset audio files from Google Drive
# Usage: ./download_audio.sh [destination_folder]
# Example: ./download_audio.sh ./audio
#
# Requirements: pip install gdown

# Google Drive Folder ID
GDRIVE_FOLDER_ID="19uz6W_Bqf1WZmegxXXn0-zPDgVNeSYPf"

if [ -z "$1" ]; then
    DLFOLDER="audio"
else
    DLFOLDER="$1"
fi

# Create destination folder
mkdir -p "$DLFOLDER"

echo "========================================"
echo "🎙️  Indonesian Debate Dataset"
echo "========================================"
echo "📊 Dataset Info:"
echo "   Total: 50 WAV files"
echo "   Duration: ~30 minutes each (25 hours total)"
echo "   Size: ~55 MB each (~2.75 GB total)"
echo "   Split: 30 train, 10 dev, 10 test"
echo ""
echo "📁 Destination: $DLFOLDER"
echo "🔗 Source: https://drive.google.com/drive/folders/$GDRIVE_FOLDER_ID"
echo "========================================"
echo ""

# Check if gdown is installed
if ! command -v gdown &> /dev/null; then
    echo "📦 Installing gdown..."
    pip install gdown -q
fi

# Check if already downloaded
EXISTING=$(ls -1 "$DLFOLDER"/debate_*.wav 2>/dev/null | wc -l)
if [ "$EXISTING" -ge 50 ]; then
    echo "✅ All 50 files already exist. Skipping download."
    echo ""
else
    echo "📥 Downloading from Google Drive..."
    echo "   (This may take a while, ~2.75 GB total)"
    echo ""
    
    # Download entire folder using gdown
    gdown --folder "https://drive.google.com/drive/folders/$GDRIVE_FOLDER_ID" -O "$DLFOLDER" --remaining-ok
fi

echo ""
echo "========================================"
echo "📋 Verification"
echo "========================================"

# Verify downloaded files
TOTAL_FILES=$(ls -1 "$DLFOLDER"/debate_*.wav 2>/dev/null | wc -l)
echo "✅ Files present: $TOTAL_FILES / 50"

if [ "$TOTAL_FILES" -eq 50 ]; then
    echo "🎉 All files downloaded successfully!"
    echo ""
    echo "💡 Next steps:"
    echo "   Train with pyannote.audio:"
    echo "   >>> from pyannote.database import get_protocol"
    echo "   >>> protocol = get_protocol('DebateIndonesianLarge.SpeakerDiarization.Default')"
else
    echo "⚠️  Some files are missing."
    echo "   Try running the script again or download manually from:"
    echo "   https://drive.google.com/drive/folders/$GDRIVE_FOLDER_ID"
fi

echo ""
echo "📁 Location: $(realpath "$DLFOLDER")"
echo "========================================"
