# Bornona for Mac

ম্যাকের জন্য **Bornona (বর্ণনা)** বাংলা কিবোর্ড লেআউট। আলাদা কোনো অ্যাপ লাগে না, macOS-এর নিজের কিবোর্ড হিসেবেই চলে।

The **Bornona** fixed Bangla keyboard layout for macOS. It is a native keyboard layout, so no extra app runs in the background.

**[Bornona ডাউনলোড / Download](https://github.com/zunnunahmed/bornona-bangla-keyboard-mac/releases/latest/download/Bornona.bundle.zip)** · **[অনলাইন টাইপিং গাইড / Online typing guide](https://zunnunahmed.github.io/bornona-bangla-keyboard-mac/guide/)**

[![Bornona typing guide: the keyboard shows which key to press next](docs/guide.png)](https://zunnunahmed.github.io/bornona-bangla-keyboard-mac/guide/)

## ম্যাকে ইনস্টল

### ধাপ ১: ডাউনলোড

**[Bornona.bundle.zip](https://github.com/zunnunahmed/bornona-bangla-keyboard-mac/releases/latest/download/Bornona.bundle.zip)** ডাউনলোড করুন। **Downloads** ফোল্ডারে ZIP-টা পাবেন। ডাবল ক্লিক করে খুলুন (Safari নিজেই খুলে দিতে পারে)।

### ধাপ ২: ফাইলটা ঠিক জায়গায় রাখুন

1. **Bornona.bundle** সিলেক্ট করে `Cmd+C` চাপুন।
2. Finder-এ `Cmd+Shift+G` চাপুন।
3. `~/Library/Keyboard Layouts` লিখে **Enter** চাপুন।
4. সেখানে `Cmd+V` চেপে পেস্ট করুন।

Windows কিবোর্ডে `Cmd`-এর জায়গায় **Windows কী** চাপুন।

### ধাপ ৩: লগ আউট করে আবার লগ ইন

**Apple মেনু → Log Out**। এটা না করলে তালিকায় Bornona না-ও আসতে পারে।

### ধাপ ৪: Bornona যোগ করুন

1. **System Settings → Keyboard** খুলুন।
2. **Input Sources**-এর পাশে **Edit** চাপুন।
3. নিচে **+** চাপুন, বাঁ দিক থেকে **Bangla** বাছুন।
4. **Bornona** বেছে **Add** চাপুন।

### ধাপ ৫: পরীক্ষা করুন

মেনু বার থেকে **Bornona** বেছে Notes-এ `H` `A` `M` `I` চাপুন। **আমি** এলে সব ঠিক আছে।

### Terminal দিয়ে (ধাপ ১ ও ২-এর বদলে)

**Terminal** খুলে এই লাইনটা পেস্ট করে **Enter** চাপুন, তারপর ধাপ ৩ থেকে করুন:

```bash
mkdir -p ~/Library/"Keyboard Layouts" && curl -fsSL https://github.com/zunnunahmed/bornona-bangla-keyboard-mac/archive/refs/heads/main.tar.gz | tar -xz -C ~/Library/"Keyboard Layouts" --strip-components=1 "*/Bornona.bundle"
```

### মুছতে চাইলে

**Input Sources** থেকে Bornona বাদ দিন, তারপর ওই ফোল্ডার থেকে **Bornona.bundle** মুছে ফেলুন।

## Install on a Mac

1. **Download:** get **[Bornona.bundle.zip](https://github.com/zunnunahmed/bornona-bangla-keyboard-mac/releases/latest/download/Bornona.bundle.zip)** and open it in Downloads.
2. **Copy the file:** select **Bornona.bundle** and press `Cmd+C`. In Finder press `Cmd+Shift+G`, enter `~/Library/Keyboard Layouts`, press Return, then press `Cmd+V`.
3. **Log out and log in again** from the Apple menu.
4. **Add it:** open **System Settings → Keyboard**, click **Edit** next to **Input Sources**, click **+**, choose **Bangla**, then **Bornona**, and click **Add**.
5. **Test it:** choose **Bornona** in the menu bar and press `H` `A` `M` `I` in Notes. You should see **আমি**.

**With Terminal,** this line replaces steps 1 and 2:

```bash
mkdir -p ~/Library/"Keyboard Layouts" && curl -fsSL https://github.com/zunnunahmed/bornona-bangla-keyboard-mac/archive/refs/heads/main.tar.gz | tar -xz -C ~/Library/"Keyboard Layouts" --strip-components=1 "*/Bornona.bundle"
```

If `Keyboard Layouts` does not exist, create a folder with that name inside `~/Library`. The Terminal line does this for you.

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

**[অনলাইনে খুলুন](https://zunnunahmed.github.io/bornona-bangla-keyboard-mac/guide/)**, ফোনেও চলে। সহজ থেকে কঠিন ৮৬টা শব্দ কোন কী দিয়ে লিখতে হয়, কিবোর্ডের ছবিতে ধাপে ধাপে দেখায়।

**[Open it online](https://zunnunahmed.github.io/bornona-bangla-keyboard-mac/guide/)**. It shows, key by key, how to type 86 words from easy to hard, or any word you enter.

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
