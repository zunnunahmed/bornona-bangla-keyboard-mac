# Bornona for Mac

ম্যাকের জন্য **Bornona (বর্ণনা)** বাংলা কিবোর্ড লেআউট। আলাদা কোনো অ্যাপ লাগে না, macOS-এর নিজের কিবোর্ড হিসেবেই চলে।

The **Bornona** fixed Bangla keyboard layout for macOS. It is a native keyboard layout, so no extra app runs in the background.

![Bornona typing guide: the keyboard shows which key to press next](docs/guide.png)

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

## কীভাবে ব্যবহার করবেন

1. **বাংলা চালু করুন:** মেনু বারের ইনপুট মেনু থেকে **Bornona** বাছুন। **ব** আইকন দেখালে বুঝবেন বাংলা চালু আছে।
2. **যেকোনো অ্যাপে লিখুন:** যেমন **আমি** লিখতে `H` `A` `M` `I`।
3. **ইংরেজিতে ফিরুন:** একই মেনু থেকে ইংরেজি কিবোর্ড বাছুন।

**এক কী-তে ভাষা বদলাতে:** **System Settings → Keyboard → Keyboard Shortcuts → Input Sources** খুলে **Select the previous input source**-এ নিজের পছন্দের কী দিন, যেমন `F12`।

**Windows কিবোর্ডে:** Alt কী-ই ম্যাকের Option। আলাদা কিছু করতে হবে না।

## How to use it

1. **Turn Bangla on:** choose **Bornona** from the input menu in the menu bar. The **ব** icon means Bangla is on.
2. **Type in any app:** for example, **আমি** is `H` `A` `M` `I`.
3. **Go back to English:** choose your English keyboard from the same menu.

**To switch with one key,** open **System Settings → Keyboard → Keyboard Shortcuts → Input Sources** and set your own key, such as `F12`, for **Select the previous input source**.

**On a Windows keyboard,** Alt is the Mac's Option key.

## কীভাবে কাজ করে

- **শুধু একটা তালিকা:** Bornona কোনো অ্যাপ নয়। কোন কী চাপলে কোন অক্ষর আসবে, তার একটা ফাইল। ম্যাক নিজেই সেটা পড়ে অক্ষর বসায়।
- **গোপনীয়তা:** এতে চলার মতো কোনো প্রোগ্রাম নেই। তাই এটা ইন্টারনেটে যায় না, আপনার লেখাও জমা রাখে না।
- **Unicode:** ফেসবুক, ইমেইল, Word বা ব্রাউজার, Unicode বাংলা চলে এমন সব জায়গায় লেখা যায়।
- **H কী:** H চাপলে ম্যাক পরের কী-র জন্য অপেক্ষা করে। পরে স্বরচিহ্ন এলে পূর্ণ স্বরবর্ণ হয় (`H` `A` = আ), অক্ষর এলে যুক্তবর্ণ হয় (`N` `H` `T` = ন্ত)।
- **শর্টকাট:** বাংলা চালু থাকলেও `Cmd+C`, `Cmd+V` আগের মতোই কাজ করে।

## How it works

- **It is only a table.** Bornona is not an app. It is a file that says which character each key gives, and macOS reads it.
- **Private.** It contains no program to run, so it does not connect to the internet or store what you type.
- **Unicode.** It works anywhere that accepts Unicode Bangla: browsers, email, Word and so on.
- **The H key.** After `H`, macOS waits for the next key. A vowel sign becomes a full vowel (`H` `A` = আ), and a letter becomes a joined letter (`N` `H` `T` = ন্ত).
- **Shortcuts.** `Cmd+C`, `Cmd+V` and the rest keep working while Bangla is on.

## সমস্যা হলে / Troubleshooting

| সমস্যা | সমাধান | Fix |
|---|---|---|
| তালিকায় Bornona নেই | ফাইলটা ঠিক ফোল্ডারে আছে কি না দেখুন, তারপর লগ আউট করে আবার লগ ইন করুন | Not in the list: check the folder, then log out and in |
| ইংরেজি অক্ষর আসছে | মেনু বারে **ব** আছে কি না দেখুন | English letters appear: check that the menu bar shows **ব** |
| H চাপার সঙ্গে সঙ্গে অক্ষর জোড়া লাগে না | এটাই স্বাভাবিক, পরের কী চাপলে জোড়া লাগবে | Letters do not join right after `H`: that is normal, they join on the next key |
| রেফ ভুল জায়গায় বসছে | রেফ চাপুন অক্ষরের **আগে** | Reph on the wrong letter: type it **before** the letter |
| পাসওয়ার্ড লেখা যাচ্ছে না | ইংরেজি কিবোর্ডে ফিরে লিখুন | Cannot type a password: switch to English first |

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
