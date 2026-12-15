## SubtitleDownloader

SubtitleDownloader is a C# API library for downloading subtitles from various multi-language subtitle sites.
It was originally developed to be used with MediaPortal plugins but it can be also used in any .NET project.

## MediaPortal 1.39 build (unofficial, 3.2.0.999)

This fork contains an unofficial **MediaPortal 1.39** build (AnyCPU, .NET Framework 4.0
target, runs on the 1.39 .NET 4.7.2 runtime) of the upstream library
(`github.com/Mediaportal-Plugin-Team/subtitledownloader`, 3.2.0).

| Item | Value |
|---|---|
| Package | `dist/SubtitleDownloader-3.2.0.999-MP139.mpe1` - 2 payload files, 309.235 B, SHA-256 `00ed398f0d6955f4fedd27d536fd63048aaa15dfe88be5cdae10a734e7439560` |
| Payload | `%Base%\SubtitleDownloader.dll` (single merged assembly, 774.144 B, 3.2.0.0, AnyCPU) and (optional group, default off) `%Base%\SubtitleDownloaders\OpenSubtitlesConfiguration.xml` |
| Build | `dotnet build SubtitleDownloader/SubtitleDownloader.csproj -c Release -f net40` (the post-build `MpeMaker` call of the upstream csproj is not available; the DLL and the ILMerge of HtmlAgilityPack 1.11.17 + SharpCompress 0.24.0 are produced) |
| Package | `python tools/build_template.py`, `MpeIndex packaging/template.xml packaging/indexed.xml` (MpeCore), `python tools/package.py`; same extension id as upstream (`50d7c352-8ae1-406d-b899-2131e03d4f1e`) |
| Runtime test | `tools/RuntimeTest.cs` (compiled for x64 and x86): assembly 3.2.0.0 loads, `SubtitleDownloaderFactory` lists 5 providers, TvSubtitles episode search returns 2 results and `SaveSubtitle` downloads a valid `.srt` (21.326 B) |

Provider status seen during the runtime test (external services, unchanged upstream code):
TvSubtitles works for TV episodes (movie queries are not supported by design);
Subdl and OpenSubtitles answer HTTP 403 without account/API key; Podnapisi no longer
resolves (`www.podnapisi.net`); MovieSubtitles throws `ArgumentException` on the changed
site; `OpenSubtitles` reads its account data from
`%Base%\SubtitleDownloaders\OpenSubtitlesConfiguration.xml`.

Install/uninstall of the MPE1 was checked with the sandbox probe (2 files installed,
2 removed, 0 leftovers).
