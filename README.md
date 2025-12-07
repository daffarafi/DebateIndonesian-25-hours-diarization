# Indonesian Debate Dataset - 25 Hours

Dataset untuk overlapped speech detection dalam bahasa Indonesia menggunakan format AMI Corpus.

## 📊 Dataset Statistics

- **Total Duration**: 25 jam
- **File Duration**: 30 menit per file
- **Total Files**: 50 files
- **Train**: 30 files (60%)
- **Dev**: 10 files (20%)
- **Test**: 10 files (20%)
- **Speakers**: 2 speakers per conversation
- **Overlap Rate**: ~65% interrupt rate
- **Format**: WAV (16kHz, mono)

## 📁 Structure

```
dataset_25_hours/
├── audio/              # Audio files (download separately, see below)
├── rttms/             # Speaker diarization annotations
│   ├── train/
│   ├── dev/
│   └── test/
├── uems/              # Evaluation segments
│   ├── train/
│   ├── dev/
│   └── test/
├── lists/             # File lists for each split
│   ├── train.meetings.txt
│   ├── dev.meetings.txt
│   └── test.meetings.txt
└── database.yml       # pyannote.database configuration
```

## 💾 Download Audio Files

**Audio files are stored separately on Google Drive due to size constraints (~2.75 GB).**

📥 **Download Link**: https://drive.google.com/drive/folders/19uz6W_Bqf1WZmegxXXn0-zPDgVNeSYPf

### Option 1: Using Download Script (Recommended)
```bash
# Python (cross-platform)
pip install gdown
python download_audio.py

# Or using bash
bash download_audio.sh
```

### Option 2: Manual Download
1. Open the Google Drive link above
2. Download all 50 WAV files
3. Place them in the `audio/` directory

```bash
# Final structure should be:
dataset_25_hours/audio/debate_0000.wav
dataset_25_hours/audio/debate_0001.wav
...
dataset_25_hours/audio/debate_0049.wav
```

## 🚀 Usage with pyannote.audio

```python
from pyannote.database import registry, FileFinder
from pyannote.audio import Model, Inference

# Load protocol
protocol = registry.get_protocol('DebateIndonesianLarge.SpeakerDiarization.Default')

# Training
for file in protocol.train():
    print(file['uri'])

# Development
for file in protocol.development():
    print(file['uri'])

# Testing
for file in protocol.test():
    print(file['uri'])
```

## 📝 RTTM Format

Speaker diarization annotations in RTTM format:
```
SPEAKER <file_id> 1 <start_time> <duration> <NA> <NA> <speaker_id> <NA> <NA>
```

Example:
```
SPEAKER debate_0000 1 0.000 2.450 <NA> <NA> SPEAKER_00 <NA> <NA>
SPEAKER debate_0000 1 2.150 1.890 <NA> <NA> SPEAKER_01 <NA> <NA>
```

## 🎯 Features

- ✅ Natural Indonesian conversation
- ✅ High overlap rate (~65%)
- ✅ Multiple debate topics (200+)
- ✅ Varied interruption patterns
- ✅ Compatible with pyannote.audio
- ✅ AMI Corpus format

## 🔧 Generation

Dataset generated using:
```bash
python generate_large_dataset_fast.py --hours 25 --folder dataset_25_hours --workers 10
```

## 📄 License

[Specify your license here]

## 📧 Contact

[Your contact information]

---

**Note**: This repository contains metadata only (RTTM, UEM, lists). Audio files must be downloaded separately from Google Drive.
