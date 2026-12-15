# Subtitle Downloader 3.2.0.999 – Port Worksheet (MediaPortal 1.39)

## What it is

`github.com/Mediaportal-Plugin-Team/subtitledownloader` is the **supporting library** (not a GUI
plugin): a C# API used by plugins such as SubCentral to search and download subtitles from several
providers. The MPE extension installs `SubtitleDownloader.dll` to `%Base%` (upstream id
`50d7c352-8ae1-406d-b899-2131e03d4f1e`) plus an optional OpenSubtitles configuration template.

## Source and build

| Item | Result |
|---|---|
| Upstream | clone of `Mediaportal-Plugin-Team/subtitledownloader`, HEAD `49e1dae` ("release 3.2.0"), version 3.2.0 |
| Build | `dotnet build SubtitleDownloader/SubtitleDownloader.csproj -c Release -f net40` (SDK 8.0.428, NuGet restore HtmlAgilityPack 1.11.17, SharpCompress 0.24.0, ILMerge 3.0.29) |
| Post-build | The csproj post-build step only fails on the missing `MpeMaker` (MediaPortal path); the DLL and the ILMerge (`/out:SubtitleDownloader.dll UNMERGED HtmlAgilityPack SharpCompress`) are produced: **774,144 B, AssemblyVersion 3.2.0.0, AnyCPU** |
| Package | `tools/build_template.py` (template from `Release/SubtitleDownloader.xmp2`, version 3.2.0.999, metadata), `MpeIndex` (`installable=1`), `tools/package.py` -> `SubtitleDownloader-3.2.0.999-MP139.mpe1`, 2 payload files, 309,235 B, SHA-256 `00ed398f0d6955f4fedd27d536fd63048aaa15dfe88be5cdae10a734e7439560` |

## Runtime test (x64 and x86, 1.39 / .NET 4.7.2)

`tools/RuntimeTest.cs`, compiled as x64 and x86 EXE against the merged DLL (`tools/bin/`):

- Assembly 3.2.0.0 loads in both bitnesses; `SubtitleDownloaderFactory.GetSubtitleDownloaderNames()`
  returns 5 providers: TvSubtitles, Subdl, Podnapisi, OpenSubtitles, MovieSubtitles.
- **TvSubtitles**: movie search intentionally throws `NotSupportedException` (TV-series provider);
  episode search `EpisodeSearchQuery("Lost", 1, 1)` returns 2 results; `SaveSubtitle` downloads a
  valid `.srt` (21,326 B).
- Other providers (external services, upstream code unchanged): Subdl 403, OpenSubtitles 403 (needs
  account/API key, configuration `%Base%\SubtitleDownloaders\OpenSubtitlesConfiguration.xml`),
  Podnapisi `www.podnapisi.net` no longer resolves, MovieSubtitles `ArgumentException: File name
  cannot be null or empty!` (site layout changed).
- Sandbox install/uninstall probe: 2 files installed, 2 removed, 0 leftovers.

## Remaining / notes

- The provider errors are external services (as of 15 December 2026), not porting defects; TvSubtitles
  works end to end. SubCentral 1.2.7.999 ships its own SubtitleDownloader.dll 3.1.4.
- Upstream branch `master` lives in the fork as `main`; `upstream` points to the original.
