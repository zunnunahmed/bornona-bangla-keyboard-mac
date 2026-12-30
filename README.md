# Bornona for Mac

ম্যাকের জন্য **Bornona (বর্ণনা)** বাংলা কিবোর্ড লেআউট। আলাদা কোনো অ্যাপ লাগে না, macOS-এর নিজের কিবোর্ড হিসেবেই চলে।

The **Bornona** fixed Bangla keyboard layout for macOS. It is a native keyboard layout, so no extra app runs in the background.

## ইনস্টল

1. ওপরের সবুজ **Code** বাটন থেকে **Download ZIP** নিন, তারপর ZIP-টা খুলুন।
2. Finder-এ **Go → Go to Folder** খুলে `~/Library/Keyboard Layouts` লিখুন।
3. **Bornona.bundle** সেখানে কপি করুন।
4. লগ আউট করে আবার লগ ইন করুন।
5. **System Settings → Keyboard → Input Sources → Edit → +** থেকে **Bangla**-র নিচে **Bornona** যোগ করুন।

## Install

1. Click the green **Code** button, choose **Download ZIP**, and open the ZIP.
2. In Finder choose **Go → Go to Folder** and enter `~/Library/Keyboard Layouts`.
3. Copy **Bornona.bundle** into that folder.
4. Log out and log in again.
5. Go to **System Settings → Keyboard → Input Sources → Edit → +** and add **Bornona**, listed under **Bangla**.

To uninstall, remove Bornona from Input Sources and delete `Bornona.bundle` from that folder.

Built and tested on macOS 27. Other versions have not been tested.

## টাইপিং গাইড / Typing guide

ZIP-এর ভেতরের `guide/index.html` ব্রাউজারে খুলুন। সহজ থেকে কঠিন ৮৬টা শব্দ কোন কী দিয়ে লিখতে হয়, কিবোর্ডের ছবিতে ধাপে ধাপে দেখায়।

Open `guide/index.html` from the ZIP in a browser. It shows, key by key, how to type 86 words from easy to hard, or any word you enter.

## নিয়ম / Rules

| নিয়ম | Rule | Example |
|---|---|---|
| স্বরচিহ্ন অক্ষরের পরে | Vowel sign after the letter | কি = `K` `I` |
| পূর্ণ স্বরবর্ণে আগে H | `H` + vowel sign gives the full vowel | আমি = `H` `A` `M` `I` |
| যুক্তবর্ণে মাঝখানে H | `H` between two letters joins them | কিন্তু = `K` `I` `N` `H` `T` `U` |
| রেফ অক্ষরের আগে | Reph before its letter: `Shift+F`, or `R` `H` | বর্ণনা = `B` `Shift+F` `Shift+N` `N` `A` |
| র-ফলা ও য-ফলা অক্ষরের পরে | Ra-phala `Shift+P`, ya-phala `Shift+V` | গ্রাম = `G` `Shift+P` `A` `M` |
| চন্দ্রবিন্দু স্বরচিহ্নের পরে | Chandrabindu after the vowel sign | চাঁদ = `C` `A` `Shift+2` `D` |

## কী ম্যাপ / Key map

| Key | &#96; | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 0 | - | = |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| **Normal** | ZWNJ | ১ | ২ | ৩ | ৪ | ৫ | ৬ | ৭ | ৮ | ৯ | ০ | - | = |
| **Shift** | ~ | ! | ◌ঁ | # | ৳ | % | ◌ঃ | ৎ | \* | ( | ) | \_ | + |

| Key | Q | W | E | R | T | Y | U | I | O | P | [ | ] | &#92; |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| **Normal** | ◌ং | ঢ | ◌ে | র | ত | ধ | ◌ু | ◌ি | ◌ো | প | [ | ] | ৱ |
| **Shift** | ঙ | ঠ | ◌ৈ | ◌ৃ | ট | থ | ◌ূ | ◌ী | ◌ৌ | ◌্র | { | } | ৰ |

| Key | A | S | D | F | G | H | J | K | L | ; | ' |
|---|---|---|---|---|---|---|---|---|---|---|---|
| **Normal** | ◌া | স | দ | ফ | গ | ◌্ | জ | ক | ল | ; | ' |
| **Shift** | অ | শ | ড | র্ | ঘ | হ | ঝ | খ | । | : | " |

| Key | Z | X | C | V | B | N | M | , | . | / |
|---|---|---|---|---|---|---|---|---|---|---|
| **Normal** | য | ষ | চ | ভ | ব | ন | ম | , | . | / |
| **Shift** | ড় | ঢ় | ছ | ◌্য | য় | ণ | ঞ | &lt; | > | ? |

**Alt (Option):** `A` আ, `I` ই, `U` উ, `E` এ, `O` ও, `R` ঋ, `K` ক্ষ, `J` জ্ঞ, `C` ঞ্চ, `G` ঙ্গ, `L` ॥, `V` য-ফলা for র‍্যাব, `0`–`9` English digits. **Alt+Shift:** `I` ঈ, `U` ঊ, `E` ঐ, `O` ঔ.

## What differs from the original

The letters are where Bornona puts them. This version adds the Alt shortcuts above, a ব icon and the Bangla listing in Input Sources.

## Build and test

Needs Python 3, Swift (Xcode Command Line Tools) and, for the guide, Node.

```bash
python3 build.py                       # src/ -> build/Bornona.bundle
python3 test/expect.py                 # list of expected key results
swiftc -O test/check.swift -o test/check
./test/check Bornona test/expect.tsv   # checks the installed layout
python3 guide/make.py "$(command -v node)"
```

## Credits and licence

- Original Bornona layout: The Safeworks (1996–98). Unicode version: OmicronLab.
- Converted from [`Bornona.avrolayout`](https://github.com/mugli/Avro-Keyboard/blob/HEAD/assets/keyboard-layouts/Bornona.avrolayout) in [mugli/Avro-Keyboard](https://github.com/mugli/Avro-Keyboard).
- This is an unofficial conversion, not made or endorsed by The Safeworks or OmicronLab.

This Source Code Form is subject to the terms of the Mozilla Public License, v. 2.0. If a copy of the MPL was not distributed with this file, You can obtain one at https://mozilla.org/MPL/2.0/. The full text is in [LICENSE](LICENSE), and it covers every file in this repository.
