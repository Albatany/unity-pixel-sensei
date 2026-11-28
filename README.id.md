<p align="center">
  <img src="docs/assets/banner.svg" alt="Unity Pixel Sensei: hentikan AI kamu menulis kode Unity 2019" width="100%">
</p>

<p align="center">
  <a href="README.md">English</a> · <b>Bahasa Indonesia</b>
</p>

# Unity Pixel Sensei

**Skill AI yang mengubah Claude, ChatGPT, Codex, Cursor, Copilot, Gemini CLI atau model lokal menjadi tutor Unity 2D pixel art yang tahu versi Unity yang kamu pakai, lalu menulis kode C# yang ringkas ala senior programmer untuk versi itu.**

Kebanyakan tutorial Unity dibuat untuk versi lama, dan kebanyakan asisten AI belajar dari tutorial itu. Hasilnya: `rb.velocity` di Unity 6, `using Cinemachine;` padahal sudah Cinemachine 3, atau `Input.GetAxis` di project yang hanya memakai Input System baru, yang langsung error saat dijalankan. Sensei mengecek versimu dulu, baru menjawab untuk versi *itu*.

> **Disarankan memakai Unity connector (jika AI workspace kamu mendukung).**
> [MCP Server](https://unity.com/blog/unity-ai-mcp-how-to-get-started) resmi dari Unity (ada di paket AI Assistant, Unity 6.0+, perlu langganan atau trial Unity AI) membuat AI bisa membaca scene, console dan project kamu secara langsung, jadi Sensei bisa mengecek, bukan menebak. Tanpa connector pun semuanya tetap jalan: tinggal tempel error atau script-mu.

---

## Sebelum / sesudah (contoh ilustrasi)

Kamu minta: *"buat player bisa jalan dan lompat"* di project Unity 6.3.

```csharp
// ❌ Jawaban umum hasil belajar dari tutorial era 2019
float h = Input.GetAxis("Horizontal");               // error: project hanya pakai Input System
rb.velocity = new Vector2(h * speed, rb.velocity.y); // sudah obsolete di Unity 6
```

```csharp
// ✅ Unity Pixel Sensei: Unity 6.0+ (diasumsikan 6.3 LTS, disebutkan dalam satu baris)
move = InputSystem.actions.FindAction("Move", true);
rb.linearVelocity = new Vector2(move.ReadValue<Vector2>().x * moveSpeed, rb.linearVelocity.y);
```
…ditambah coyote time, jump buffer, langkah setup di Editor, dan satu baris tentang apa yang sengaja dilewati. Script lengkap: [`PlayerController2D.cs`](skills/unity-pixel-sensei/assets/templates/PlayerController2D.cs).

## Fitur

| | |
|---|---|
| 🧭 **Version Gate** | Membaca versi Unity (dari ucapanmu, `ProjectVersion.txt`, atau script detektor) sebelum menulis kode. Tidak diketahui? Diasumsikan **6.3 LTS** dan Sensei memberitahumu. |
| 🛠 **Mode Build** | Script lengkap siap copy-paste plus langkah singkat di Editor. |
| 🎓 **Mode Teach** | Alur dosen: tujuan → konsep + alasannya → contoh → latihan → kuis → langkah berikutnya. Kurikulum 12 modul dari nol sampai rilis di itch.io. Menjawab dalam bahasamu. |
| 🔁 **Mode Upgrade** | Tempel kode dari tutorial YouTube lama, dapatkan versi yang sudah diperbaiki plus tabel `lama → baru · alasan · sejak versi`. |
| 🐞 **Mode Debug** | Pohon keputusan untuk NullReference, error Input System, pixel art buram/bergetar, static yang tidak ter-reset di Unity 6.6, dan lainnya. |
| 🥷 **Mode AceBreaker** | Gaya khas (opsional) dari game pixel art yang sudah dirilis penulisnya: manager persisten, fade pakai unscaled time, UI yang "juicy", pencahayaan moody. |
| ✂️ **Lean Code** | Aturan "senior dev yang malas" terinspirasi *ponytail*: solusi lengkap terkecil, pakai fitur bawaan Unity dulu, tanpa abstraksi spekulatif, komentar hanya untuk *alasan*. |
| 🪶 **Hemat token** | SKILL.md ≈1,5 ribu token. 12 file referensi kecil (≈700 token per file) hanya dibuka saat dibutuhkan. Edit hanya menampilkan bagian yang berubah. |
| 🔍 **Auditor project** | `audit_project.py` memindai C# kamu untuk API yang usang *untuk versimu* (13 aturan, masing-masing bersumber dari dokumentasi Unity). |
| 🎨 **Pixel art mendalam** | Strategi PPU, import settings, Pixel Perfect Camera URP, Aseprite Importer, tilemap + Rule Tile, 2D lights, resep atmosfer. |

## Instalasi

| Di mana | Caranya |
|---|---|
| **Claude Code** | `/plugin marketplace add Albatany/unity-pixel-sensei` lalu `/plugin install unity-pixel-sensei@unity-pixel-sensei` |
| **Aplikasi Claude** | Upload [`dist/unity-pixel-sensei.zip`](dist/unity-pixel-sensei.zip) di pengaturan Skills |
| **ChatGPT** | Skills → Create → *Upload from your computer* → [`dist/unity-pixel-sensei.zip`](dist/unity-pixel-sensei.zip) · [panduan](adapters/chatgpt/README.md) |
| **Codex, Cursor, GitHub Copilot, Gemini CLI, OpenCode, Goose, Cline…** | `npx skills add Albatany/unity-pixel-sensei` |
| **Klien Agent Plugins 1.0** | `npx plugins add Albatany/unity-pixel-sensei` |
| **Ollama** | `ollama create unity-sensei -f dist/Modelfile` · [panduan](adapters/local-models/README.md) |
| **LM Studio / Open WebUI / chat apa pun** | Tempel [`dist/system-prompt-lite.md`](dist/system-prompt-lite.md) (≈5 ribu token) atau [`-full`](dist/system-prompt-full.md) (≈14 ribu) sebagai system prompt |
| **Manual** | Salin folder [`skills/unity-pixel-sensei/`](skills/unity-pixel-sensei) ke folder skills agent kamu |

## Coba

```text
Ajari aku tilemap dengan collision di Unity 6.3, aku pemula.
Kode tutorial ini dari 2021, buat supaya jalan di Unity 6.6: <tempel kode>
Pixel art-ku buram dan bergetar saat kamera bergerak.
Tambahkan sistem dialog dengan efek mesin ketik, gaya AceBreaker.
Buat kuis 5 soal tentang Rigidbody2D untuk kelasku.
```

Slash command di Claude Code: `/sensei-lesson`, `/sensei-upgrade`, `/sensei-audit`, `/sensei-pixel-setup`, `/sensei-acebreaker`.

## Auditor

```bash
python skills/unity-pixel-sensei/scripts/audit_project.py path/ke/GameKu
```
Output asli (baris panjang dipotong) pada project demo berisi kode era tutorial lama:
```text
Unity 6.6: 2 error, 3 warning, 1 info
[error  ] Assets/Scripts/PlayerMovement.cs:2   Cinemachine 3 moved to the Unity.Cinemachine namespace.  -> using Unity.Cinemachine;
[error  ] Assets/Scripts/PlayerMovement.cs:11  Legacy UnityEngine.Input call. Throws InvalidOperationException: Active Input Handling is Input System only.
[warning] Assets/Scripts/PlayerMovement.cs:12  Rigidbody(2D).velocity was renamed in Unity 6.  -> Use linearVelocity (linearVelocityX/Y).
[warning] Assets/Scripts/PlayerMovement.cs:13  FindObject(s)OfType is obsolete since Unity 6.  -> Use FindAnyObjectByType / FindObjectsByType(...)
[warning] Assets/Scripts/PlayerMovement.cs:13  Replaced by CinemachineCamera in Cinemachine 3.
[info   ] Assets/Scripts/PlayerMovement.cs:6   New Unity 6.6 projects skip domain reload: statics keep values between Play sessions.
```
Butuh Python 3.8+, tanpa dependensi. `--version` menerima `6.3`, `6000.3.2f1` atau `2022.3`. Pakai `--format markdown|json` untuk laporan dan CI.

## Cakupan versi

| Versi | Yang dipahami Sensei |
|---|---|
| 2019.4 – 2022.3 LTS | Namespace 2D Experimental → `Rendering.Universal`, kehadiran Aseprite Importer, Cinemachine 2 vs 3 |
| 6.0 LTS | `linearVelocity` / `linearDamping`, `bodyType`, `FindAnyObjectByType`, Input System jadi default, TMP di dalam uGUI, Render Graph |
| 6.3 LTS | Fisika 2D low-level Box2D v3, mesh 3D di renderer 2D |
| 6.4 – 6.5 | `EntityId` menggantikan InstanceID, Compatibility Mode URP dihapus, `PhysicsCore2D`, custom 2D light & shadow, Built-In RP deprecated, `[AutoStaticsCleanup]` |
| 6.6 | Tanpa domain reload secara default (reset static-mu!), `Dictionary` bisa diserialisasi, rendering layer untuk 2D light |

Diverifikasi dengan dokumentasi resmi Unity pada 28-11-2026. Tabel lengkap beserta sumber: [`api-migration.md`](skills/unity-pixel-sensei/references/versions/api-migration.md) · [`version-matrix.md`](skills/unity-pixel-sensei/references/versions/version-matrix.md). Lebih baru dari 6.6? Sensei akan bilang, bukan mengarang API.

## Struktur repo

```text
skills/unity-pixel-sensei/   skill-nya: SKILL.md, references/, scripts/, assets/templates/, evals/
commands/                    slash command Claude Code
dist/                        zip, system prompt, Modelfile Ollama (python tools/build.py)
adapters/                    panduan ChatGPT dan model lokal
tools/ tests/                validator, build, test suite (CI menjalankannya tiap push)
```

## FAQ

**Cuma bisa di Claude?** Tidak. Skill ini Markdown biasa dengan standar terbuka Agent Skills; lihat tabel instalasi.
**Kode C#-nya dites?** CI meng-compile semua template (terhadap stub API Unity) dan mengecek API usang. Target Unity 6.x. Tetap tes di editor-mu, dan buka issue kalau ada yang rusak.
**Fakta versinya dari mana?** Dokumentasi, upgrade guide dan release notes Unity, ditautkan per baris.

## Kontribusi

Baca [CONTRIBUTING.md](CONTRIBUTING.md).

## Kredit

Dibuat oleh **Albatany** ([AceBreaker](https://github.com/Albatany)). Aturan Lean Code terinspirasi skill *ponytail*. Tidak berafiliasi dengan Unity Technologies. "Unity" adalah merek dagang Unity Technologies.

Kalau Sensei menyelamatkanmu dari satu error `velocity`, ⭐ membantu developer lain menemukannya.

MIT © 2026 Albatany
